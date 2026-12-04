"""Build the public ErgoSkills package from an explicit runtime allowlist."""

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tempfile
import time

import yaml


MANIFEST_PATHS = {
    "portable": "plugin.json",
    "codex-compat": ".codex-plugin/plugin.json",
}
SCHEMA_URL = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"


def _source_bytes(root: Path, value: str) -> bytes:
    if not isinstance(value, str) or "\\" in value or ":" in value or "\0" in value:
        raise ValueError(f"Expected a relative path, got {value!r}")
    relative = PurePosixPath(value)
    if (
        not relative.parts
        or relative.is_absolute()
        or ".." in relative.parts
        or relative.as_posix() != value
        or any(part.endswith((".", " ")) for part in relative.parts)
    ):
        raise ValueError(f"Expected a relative path, got {value!r}")
    path = (root / relative).resolve()
    if not path.is_relative_to(root):
        raise ValueError(f"{value!r} resolves outside the source tree")
    if not path.is_file():
        raise ValueError(f"{value!r} is not a file")
    return path.read_bytes()


def _read_object(root: Path, path: str) -> dict:
    data = json.loads(_source_bytes(root, path))
    if not isinstance(data, dict):
        raise ValueError(f"{path!r} must contain a JSON object")
    return data


def _skill_name(contents: bytes, entrypoint: str) -> str:
    lines = contents.decode("utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError(f"{entrypoint!r} must start with SKILL frontmatter")
    end = lines.index("---", 1)
    metadata = yaml.safe_load("\n".join(lines[1:end]))
    if not isinstance(metadata, dict):
        raise ValueError(f"{entrypoint!r} has invalid SKILL frontmatter")
    name = metadata.get("name")
    description = metadata.get("description")
    if not isinstance(name, str) or len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError(f"{entrypoint!r} has an invalid skill name")
    if not isinstance(description, str) or not description.strip():
        raise ValueError(f"{entrypoint!r} needs a nonempty skill description")
    return name


def _public_payload(root: Path, packages: list) -> tuple[list[dict], dict[str, bytes]]:
    if not isinstance(packages, list) or not packages:
        raise ValueError("The build recipe needs a nonempty public_packages list")

    skills = []
    files = {}
    names = set()
    for package in packages:
        contract = _read_object(root, package["contract"])
        entrypoint = contract["entrypoint"]
        allowlist_path = package["runtime_files"]
        allowlist = _read_object(root, allowlist_path)["files"]
        if not isinstance(allowlist, list) or entrypoint not in allowlist:
            raise ValueError(f"{allowlist_path!r} must list the skill entrypoint")

        name = _skill_name(_source_bytes(root, entrypoint), entrypoint)
        if name in names:
            raise ValueError(f"Duplicate skill name: {name}")
        names.add(name)

        target_root = f"skills/{name}"
        relative_paths = set()
        for relative in allowlist:
            data = _source_bytes(root, relative)
            bundled_name = "SKILL.md" if relative == entrypoint else relative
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
    if not all(isinstance(value, str) and value for value in (bundle_version, core_api_version)):
        raise ValueError("Bundle and Core API versions must be nonempty strings")
    skills, files = _public_payload(root, recipe["public_packages"])
    revision, dirty = _git_state(root)
    if revision != initial_revision:
        raise ValueError("Source revision changed while reading the bundle inputs")

    manifest = {
        "name": "ergoskills",
        "version": bundle_version,
        "description": "Reusable scientific writing skills and validation for ErgoSkills.",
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
