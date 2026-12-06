"""Build the public ErgoSkills package from an explicit runtime allowlist."""

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tempfile
import time

import yaml


if __name__ == "__main__" and not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from ergoskills.contracts import parse_skill_name, resolve_source_file, validate_catalog


MANIFEST_PATHS = {
    "portable": "plugin.json",
    "codex-compat": ".codex-plugin/plugin.json",
}
SCHEMA_URL = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
CORE_ID = "ergoskills.core"
SCIENCE_ID = "ergoskills.science.scientific-writing"


def _source_bytes(root: Path, value: str) -> bytes:
    return resolve_source_file(root, value).read_bytes()


def _read_object(root: Path, path: str) -> dict:
    data = json.loads(_source_bytes(root, path))
    if not isinstance(data, dict):
        raise ValueError(f"{path!r} must contain a JSON object")
    return data


def _check_science_resources(root: Path, package_root: PurePosixPath, allowlist: list[str]) -> None:
    manifest = _read_object(root, (package_root / "manifest.json").as_posix())
    local_resources = {manifest["entrypoint"], "claims.yaml"}
    for group in ("core_modules", "validation_modules", "domain_modules"):
        local_resources.update(manifest[group])
    local_resources.update(manifest["validation"].values())
    required = {(package_root / path).as_posix() for path in local_resources}
    required.update(("LICENSE", "requirements.txt"))
    missing = required.difference(allowlist)
    if missing:
        raise ValueError(f"Missing Science runtime resources: {', '.join(sorted(missing))}")


def _with_shared_policy(contents: str, policy: str) -> bytes:
    if policy in contents:
        raise ValueError("The entrypoint already contains the shared Core policy")
    lines = contents.splitlines(keepends=True)
    closing = next(index for index, line in enumerate(lines[1:], 1) if line.splitlines() == ["---"])
    lines.insert(closing + 1, f"\n{policy}\n\n")
    return "".join(lines).encode("utf-8")


def _public_payload(
    root: Path, packages: list, core_api_version: str, *, shared_policy_path: str | None = None,
) -> tuple[list[dict], dict[str, bytes]]:
    if not isinstance(packages, list) or not packages:
        raise ValueError("The build recipe needs a nonempty public_packages list")

    catalog = [json.loads(_source_bytes(root, package["contract"])) for package in packages]
    issues = validate_catalog(root, catalog, core_api_version)
    if issues:
        details = "\n".join(
            f"{issue['code']} [{issue['skill_id']}]: {issue['message']}" for issue in issues
        )
        raise ValueError(f"Invalid public skill catalog\n{details}")

    has_core = any(contract["id"] == CORE_ID for contract in catalog)
    if has_core != (shared_policy_path is not None):
        raise ValueError("The build recipe must declare shared_policy when it includes Core")
    policy = None
    if shared_policy_path is not None:
        policy = _source_bytes(root, shared_policy_path).decode("utf-8").strip()
        if not policy:
            raise ValueError("The shared_policy source must be nonempty")

    skills = []
    files = {}
    names = set()
    for package, contract in zip(packages, catalog, strict=True):
        entrypoint = contract["entrypoint"]
        package_root = PurePosixPath(entrypoint).parent
        allowlist_path = package["runtime_files"]
        allowlist = _read_object(root, allowlist_path)["files"]
        if (
            not isinstance(allowlist, list)
            or any(not isinstance(path, str) for path in allowlist)
            or entrypoint not in allowlist
        ):
            raise ValueError(f"{allowlist_path!r} must list relative paths including the skill entrypoint")
        if contract["id"] == SCIENCE_ID:
            _check_science_resources(root, package_root, allowlist)
        if shared_policy_path in allowlist:
            raise ValueError("The shared_policy source is embedded in entrypoints")

        entry_contents = _source_bytes(root, entrypoint)
        entry_text = entry_contents.decode("utf-8")
        name = parse_skill_name(entry_text)
        if policy is not None:
            entry_contents = _with_shared_policy(entry_text, policy)
        if name in names:
            raise ValueError(f"Duplicate skill name: {name}")
        names.add(name)

        target_root = f"skills/{name}"
        relative_paths = set()
        for relative in allowlist:
            if relative == entrypoint:
                bundled_name = "SKILL.md"
                data = entry_contents
            else:
                data = _source_bytes(root, relative)
                source_path = PurePosixPath(relative)
                if source_path.is_relative_to(package_root):
                    source_path = source_path.relative_to(package_root)
                bundled_name = source_path.as_posix()
            path_key = bundled_name.casefold()
            if path_key in relative_paths:
                raise ValueError(f"Duplicate runtime path for {name}: {bundled_name}")
            relative_paths.add(path_key)
            files[f"{target_root}/{bundled_name}"] = data

        skills.append({
            "id": contract["id"],
            "name": name,
            "version": contract["version"],
            "entrypoint": f"{target_root}/SKILL.md",
        })

    return skills, files


def _git_state(root: Path) -> tuple[str, bool]:
    command = ["git", "--no-optional-locks", "-C", str(root)]
    identity = subprocess.check_output(
        [*command, "rev-parse", "--show-toplevel", "HEAD"], encoding="utf-8",
    ).splitlines()
    top_level, revision = identity
    if Path(top_level).resolve() != root:
        raise ValueError("The source path must be the root of the Git checkout")
    status = subprocess.check_output(
        [*command, "status", "--porcelain", "--untracked-files=all"],
        encoding="utf-8",
    )
    return revision, bool(status.strip())


def _publish_bundle(staged: Path, output: Path) -> None:
    delays = (0.02, 0.05, 0.1, 0.2)
    for attempt in range(len(delays) + 1):
        if output.exists() or output.is_symlink():
            raise FileExistsError(f"Bundle destination already exists: {output}")
        try:
            staged.rename(output)
            return
        except PermissionError as exc:
            if getattr(exc, "winerror", None) not in {5, 32, 33} or attempt == len(delays):
                raise
            time.sleep(delays[attempt])


def build_bundle(repo_root: Path, output_dir: Path, *, manifest_kind: str) -> dict:
    """Write a new package outside the checkout and return its build receipt."""
    if manifest_kind not in MANIFEST_PATHS:
        raise ValueError(f"Unknown manifest layout: {manifest_kind}")

    root = repo_root.resolve()
    if output_dir.exists() or output_dir.is_symlink():
        raise FileExistsError(f"Bundle destination already exists: {output_dir}")
    output = output_dir.parent.resolve(strict=True) / output_dir.name
    if output.is_relative_to(root):
        raise ValueError("The bundle destination must be outside the source checkout")

    initial_revision, initially_dirty = _git_state(root)
    recipe = _read_object(root, "ergoskills.build.json")
    bundle_version = recipe["bundle_version"]
    core_api_version = recipe["core_api_version"]
    if not isinstance(bundle_version, str) or not bundle_version:
        raise ValueError("Bundle version must be a nonempty string")
    skills, files = _public_payload(
        root, recipe["public_packages"], core_api_version,
        shared_policy_path=recipe.get("shared_policy"),
    )
    revision, dirty = _git_state(root)
    if revision != initial_revision:
        raise ValueError("Source revision changed while reading the bundle inputs")

    manifest = {
        "name": "ergoskills",
        "version": bundle_version,
        "description": "ErgoSkills routing, software engineering, scientific writing, and validation.",
        "license": "MIT",
    }
    if manifest_kind == "portable":
        manifest["$schema"] = SCHEMA_URL
    else:
        manifest["skills"] = "./skills/"
    files[MANIFEST_PATHS[manifest_kind]] = (json.dumps(manifest, indent=2) + "\n").encode("utf-8")

    receipt = {
        "bundle_version": bundle_version,
        "core_api_version": core_api_version,
        "source_revision": revision,
        "source_dirty": initially_dirty or dirty,
        "manifest_kind": manifest_kind,
        "skills": skills,
        "files": [
            {"path": path, "sha256": hashlib.sha256(files[path]).hexdigest()}
            for path in sorted(files)
        ],
    }

    with tempfile.TemporaryDirectory(prefix=".ergoskills-", dir=output.parent) as temp:
        staged = Path(temp) / "bundle"
        for relative, data in files.items():
            destination = staged / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(data)
        _publish_bundle(staged, output)

    return receipt


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="Source Git checkout root")
    parser.add_argument("--out", type=Path, required=True, help="New package directory outside the checkout")
    parser.add_argument("--manifest-kind", choices=MANIFEST_PATHS, default="portable")
    args = parser.parse_args()
    try:
        receipt = build_bundle(args.source, args.out, manifest_kind=args.manifest_kind)
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError, yaml.YAMLError) as exc:
        print(f"Build failed: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(receipt, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
