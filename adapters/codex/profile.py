"""Inspect a separate local Codex package and check managed profile admission."""

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess

import yaml

from ergoskills._schemas import error_message
from ergoskills.contracts import parse_skill_name, resolve_source_file, valid_version
from ergoskills.extensions import admit_extension, profile_validator


DESCRIPTOR_VALIDATOR = profile_validator("descriptor")


def _raise_walk_error(error: OSError) -> None:
    raise error


def _snapshot(root: Path) -> dict[str, bytes]:
    files = {}
    seen = set()
    for folder, directories, filenames in root.walk(on_error=_raise_walk_error):
        if folder == root and ".git" in directories:
            directories.remove(".git")
        for name in [*directories, *filenames]:
            if folder == root and name == ".git":
                continue
            path = folder / name
            relative = path.relative_to(root).as_posix()
            key = relative.casefold()
            if key in seen or name.casefold() == ".git" or path.is_symlink() or path.is_junction():
                raise ValueError(f"Unsupported package path: {relative!r}")
            seen.add(key)
            if name in filenames:
                files[relative] = resolve_source_file(root, relative).read_bytes()
    return files


def _snapshot_digest(files: dict[str, bytes]) -> str:
    inventory = {path: hashlib.sha256(data).hexdigest() for path, data in files.items()}
    encoded = json.dumps(inventory, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")
    return hashlib.sha256(encoded).hexdigest()


def _git(root: Path, *arguments: str) -> bytes:
    env = {key: value for key, value in os.environ.items() if not key.upper().startswith("GIT_")}
    env.update(
        GIT_OPTIONAL_LOCKS="0", GIT_NO_REPLACE_OBJECTS="1", GIT_NO_LAZY_FETCH="1",
        GIT_ALLOW_PROTOCOL="", GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
    )
    return subprocess.check_output(
        ["git", "-C", str(root), *arguments], env=env, stderr=subprocess.PIPE, timeout=30,
    )


def _object_id(algorithm: str, kind: str, data: bytes) -> str:
    hasher = hashlib.new(algorithm)
    hasher.update(f"{kind} {len(data)}\0".encode("ascii"))
    hasher.update(data)
    return hasher.hexdigest()


def _checked_object(root: Path, kind: str, oid: str, algorithm: str) -> bytes:
    width = hashlib.new(algorithm).digest_size * 2
    if len(oid) != width or re.fullmatch(r"[0-9a-f]+", oid) is None:
        raise ValueError(f"Invalid Git {kind} object ID")
    data = _git(root, "cat-file", kind, oid)
    if _object_id(algorithm, kind, data) != oid:
        raise ValueError(f"Git object integrity check failed for {kind}")
    return data


def _tree_files(root: Path, tree_id: str, algorithm: str) -> dict[str, str]:
    files = {}
    pending = [(tree_id, "")]
    width = hashlib.new(algorithm).digest_size
    while pending:
        oid, prefix = pending.pop()
        data = _checked_object(root, "tree", oid, algorithm)
        offset = 0
        while offset < len(data):
            mode_end = data.index(b" ", offset)
            path_end = data.index(b"\0", mode_end + 1)
            name = data[mode_end + 1:path_end].decode("utf-8")
            object_end = path_end + 1 + width
            if not name or "/" in name or name in {".", ".."} or object_end > len(data):
                raise ValueError("Malformed Git tree entry in extension checkout")
            path = prefix + name
            mode = data[offset:mode_end]
            object_id = data[path_end + 1:object_end].hex()
            if mode == b"40000":
                pending.append((object_id, path + "/"))
            elif mode in {b"100644", b"100755"} and path not in files:
                files[path] = object_id
            else:
                raise ValueError("A revision-pinned package must contain unique regular Git files")
            offset = object_end
    return files


def _verified_revision(root: Path, files: dict[str, bytes], source: str) -> str:
    metadata = root / ".git"
    if (
        not metadata.is_dir() or metadata.is_symlink() or metadata.is_junction()
        or (metadata / "commondir").exists() or (metadata / "objects" / "info" / "alternates").exists()
    ):
        raise ValueError("A revision pin requires a curator-managed checkout with local Git metadata")
    top, revision = _git(root, "rev-parse", "--show-toplevel", "HEAD").decode("utf-8").splitlines()
    if Path(top).resolve() != root:
        raise ValueError("A revision pin requires the root of the local extension Git checkout")
    origins = _git(root, "config", "--local", "--no-includes", "--get-all", "remote.origin.url")
    if origins.decode("utf-8").splitlines() != [source]:
        raise ValueError("The Git origin differs from the extension source")
    algorithm = {40: "sha1", 64: "sha256"}.get(len(revision))
    if algorithm is None:
        raise ValueError("Unsupported Git object format in extension checkout")
    header = _checked_object(root, "commit", revision, algorithm).split(b"\n", 1)[0]
    if not header.startswith(b"tree "):
        raise ValueError("The Git commit does not identify a tree")
    objects = _tree_files(root, header[5:].decode("ascii"), algorithm)
    if files.keys() != objects.keys():
        raise ValueError("Package file inventory differs from the Git revision")
    for path, data in files.items():
        if _object_id(algorithm, "blob", data) != objects[path]:
            raise ValueError(f"Package file {path!r} differs from the Git revision bytes")
    if _git(root, "rev-parse", "HEAD").decode("ascii").strip() != revision:
        raise ValueError("The extension Git revision changed during inspection")
    return revision


def inspect_extension(package_root: Path, *, verify_revision: bool = False) -> dict:
    """Derive skill identities and pins from a local package without executing it."""
    root = package_root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("The extension must be a local package directory")
    files = _snapshot(root)
    manifest_paths = files.keys() & {"plugin.json", ".codex-plugin/plugin.json"}
    if len(manifest_paths) != 1:
        raise ValueError("The extension needs exactly one Codex package manifest")
    manifest = json.loads(files[next(iter(manifest_paths))])
    if (
        not isinstance(manifest, dict)
        or not isinstance(manifest.get("name"), str)
        or re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", manifest["name"]) is None
        or len(manifest["name"]) > 64
        or manifest["name"] == "ergoskills"
        or not valid_version(manifest.get("version"))
        or manifest.get("skills", "./skills/") != "./skills/"
    ):
        raise ValueError("The extension needs its own package name and the standard skills directory")

    descriptor = json.loads(files["ergoskills.extension.json"])
    schema_error = next(DESCRIPTOR_VALIDATOR.iter_errors(descriptor), None)
    if schema_error is not None:
        raise ValueError(f"Invalid extension descriptor: {error_message(schema_error)}")
    contract_files = descriptor.pop("contract_files")
    skills = []
    expected = set()
    for filename in contract_files:
        contract = json.loads(files[filename])
        if not isinstance(contract, dict) or not isinstance(contract.get("entrypoint"), str):
            raise ValueError(f"Invalid skill contract in {filename!r}")
        entrypoint = contract["entrypoint"]
        try:
            name = parse_skill_name(files[entrypoint].decode("utf-8"))
        except (ValueError, yaml.YAMLError) as exc:
            raise ValueError(f"Invalid skill frontmatter in {entrypoint!r}") from exc
        if entrypoint != f"skills/{name}/SKILL.md":
            raise ValueError(f"Unexpected extension entrypoint: {entrypoint!r}")
        expected.add(entrypoint)
        skills.append({"name": name, "contract": contract})

    actual = {
        path for path in files
        if path.split("/", 1)[0].casefold() == "skills" and PurePosixPath(path).name.casefold() == "skill.md"
    }
    if expected != actual:
        raise ValueError("The extension contains undeclared or missing skill entrypoints")

    observation = {
        **descriptor, "package_name": manifest["name"], "skills": skills, "sha256": _snapshot_digest(files),
    }
    if verify_revision:
        observation["revision"] = _verified_revision(root, files, descriptor["source"])
    return observation


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    inspect = commands.add_parser("inspect", help="Derive the local package observation")
    check = commands.add_parser("check", help="Check a local package against a managed profile")
    for command in (inspect, check):
        command.add_argument("--extension", type=Path, required=True)
        command.add_argument("--verify-revision", action="store_true", help="Verify the revision of a curator-managed local Git checkout")
    check.add_argument("--profile", type=Path, required=True)
    check.add_argument("--installed-catalog", type=Path, required=True)
    check.add_argument("--core-api-version", required=True)
    args = parser.parse_args()
    try:
        observation = inspect_extension(args.extension, verify_revision=args.verify_revision)
        if args.action == "inspect":
            print(json.dumps(observation, indent=2))
            return 0
        profile = json.loads(args.profile.read_bytes())
        installed = json.loads(args.installed_catalog.read_bytes())
        issues = admit_extension(profile, observation, installed, args.core_api_version)
    except (OSError, KeyError, ValueError, subprocess.SubprocessError) as exc:
        print(json.dumps({"valid": False, "issues": [{"code": "INPUT_INVALID", "message": str(exc)}]}))
        return 2
    print(json.dumps({"valid": not issues, "issues": issues}, indent=2))
    return int(bool(issues))


if __name__ == "__main__":
    raise SystemExit(main())
