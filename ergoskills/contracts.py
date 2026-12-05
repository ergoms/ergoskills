"""Validate portable ErgoSkills contracts and the required dependency graph."""

import argparse
from graphlib import CycleError, TopologicalSorter
import json
from pathlib import Path, PurePosixPath, PureWindowsPath
import re

import yaml

from ._schemas import error_message, load_validator


VALIDATOR = load_validator("skill.schema.json")
CORE_API_ID = "ergoskills.core-api"
VERSION_PATTERN = re.compile(VALIDATOR.schema["$defs"]["version"]["pattern"])


def resolve_source_file(root: Path, value: str) -> Path:
    """Resolve an existing checkout-relative file using portable path spelling."""
    if not isinstance(value, str) or re.search(r'[\\:<>|?*"\x00-\x1f]', value):
        raise ValueError(f"Expected a relative path, got {value!r}")
    relative = PurePosixPath(value)
    if (
        relative.is_absolute()
        or not relative.parts
        or relative.as_posix() != value
        or ".." in relative.parts
        or any(part.endswith((".", " ")) or PureWindowsPath(part).is_reserved() for part in relative.parts)
    ):
        raise ValueError(f"Expected a relative path, got {value!r}")
    root = root.resolve()
    try:
        path = (root / relative).resolve(strict=True)
    except FileNotFoundError as exc:
        raise FileNotFoundError(f"{value!r} is not a file inside the source checkout") from exc
    except RuntimeError as exc:
        raise ValueError(f"{value!r} has a filesystem link loop") from exc
    if not path.is_relative_to(root):
        raise ValueError(f"{value!r} resolves outside the source checkout")
    if not path.is_file():
        raise FileNotFoundError(f"{value!r} is not a file inside the source checkout")
    return path


def parse_skill_name(contents: str) -> str:
    """Read the canonical runtime name and validate its companion description."""
    lines = contents.splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("Skill entrypoint must start with SKILL frontmatter")
    frontmatter = "\n".join(lines[1:lines.index("---", 1)])
    node = yaml.compose(frontmatter, Loader=yaml.SafeLoader)
    if not isinstance(node, yaml.MappingNode):
        raise ValueError("SKILL frontmatter must be a mapping")
    keys = [key.value for key, _ in node.value if isinstance(key, yaml.ScalarNode)]
    if keys.count("name") != 1 or keys.count("description") != 1:
        raise ValueError("SKILL frontmatter needs one name and one description")
    if any(key.tag == "tag:yaml.org,2002:merge" for key, _ in node.value):
        raise ValueError("SKILL frontmatter must define its metadata directly")
    metadata = yaml.safe_load(frontmatter)
    name = metadata.get("name")
    description = metadata.get("description")
    if not isinstance(name, str) or len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError("Invalid skill name")
    if not isinstance(description, str) or not description.strip():
        raise ValueError("Skill description must be nonempty")
    return name


def _version(version: str) -> tuple[int, ...]:
    return tuple(map(int, version.split(".")))


def version_matches(version: str, constraint: str | dict) -> bool:
    if isinstance(constraint, str):
        return version == constraint
    return _version(constraint["min_inclusive"]) <= _version(version) < _version(constraint["max_exclusive"])


def valid_version(value: object) -> bool:
    return isinstance(value, str) and len(value) <= 64 and VERSION_PATTERN.fullmatch(value) is not None


def validate_catalog(repo_root: Path, contracts: list[dict], core_api_version: str) -> list[dict]:
    """Return machine-readable issues for a catalog and its target Core API."""
    issues = []

    def issue(code, skill_id, message):
        issues.append({"code": code, "skill_id": skill_id, "message": message})

    if not valid_version(core_api_version):
        issue("SCHEMA_INVALID", CORE_API_ID, "Core API version must have the form major.minor.patch")
        return issues
    if not isinstance(contracts, list):
        issue("SCHEMA_INVALID", None, "Catalog must be a JSON array")
        return issues

    by_id = {}
    by_name = {}
    for contract in contracts:
        raw_id = contract.get("id") if isinstance(contract, dict) else None
        skill_id = raw_id if isinstance(raw_id, str) else None
        errors = sorted(VALIDATOR.iter_errors(contract), key=lambda error: error.json_path)
        if errors:
            for error in errors:
                issue("SCHEMA_INVALID", skill_id, error_message(error))
            continue
        if skill_id in by_id:
            issue("DUPLICATE_ID", skill_id, "Skill ID already exists in this catalog")
        else:
            by_id[skill_id] = contract

        entrypoint = contract["entrypoint"]
        try:
            path = resolve_source_file(repo_root, entrypoint)
            name = parse_skill_name(path.read_text(encoding="utf-8"))
        except FileNotFoundError as exc:
            issue("ENTRYPOINT_MISSING", skill_id, str(exc))
            continue
        except (OSError, ValueError, yaml.YAMLError) as exc:
            issue("ENTRYPOINT_INVALID", skill_id, f"{entrypoint!r}: {exc}")
            continue
        if name in by_name:
            issue("DUPLICATE_NAME", skill_id, f"Skill name {name!r} already belongs to {by_name[name]}")
        else:
            by_name[name] = skill_id

    issues.extend(validate_dependencies(by_id, core_api_version))
    return issues


def validate_dependencies(
    by_id: dict[str, dict], core_api_version: str, installed_versions: dict[str, str] | None = None,
) -> list[dict]:
    """Check links in schema-validated contracts against the available versions."""
    issues = []

    def issue(code, skill_id, message):
        issues.append({"code": code, "skill_id": skill_id, "message": message})

    versions = dict(installed_versions or {})
    versions.update({skill_id: contract["version"] for skill_id, contract in by_id.items()})
    versions[CORE_API_ID] = core_api_version
    graph = {skill_id: [] for skill_id in by_id}
    for skill_id, contract in by_id.items():
        for group in ("requires", "optional"):
            for dependency in contract[group]:
                target = dependency["id"]
                constraint = dependency["version"]
                if isinstance(constraint, dict) and (
                    _version(constraint["min_inclusive"]) >= _version(constraint["max_exclusive"])
                ):
                    issue("DEPENDENCY_VERSION", skill_id, f"{target} requires an increasing version range")
                    continue
                if group == "optional":
                    continue
                if target not in versions:
                    issue("DEPENDENCY_MISSING", skill_id, f"Required dependency {target} is missing")
                    continue
                if not version_matches(versions[target], constraint):
                    issue(
                        "DEPENDENCY_VERSION", skill_id,
                        f"Required dependency {target} has version {versions[target]}, expected {constraint}",
                    )
                if target in graph:
                    graph[skill_id].append(target)

    try:
        TopologicalSorter(graph).prepare()
    except CycleError as exc:
        cycle = list(reversed(exc.args[1]))
        issue("DEPENDENCY_CYCLE", cycle[0], "Required dependency cycle: " + " -> ".join(cycle))
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("catalog", type=Path, help="JSON file containing the skill contracts")
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--core-api-version", required=True)
    args = parser.parse_args()
    try:
        contracts = json.loads(args.catalog.read_bytes())
    except (OSError, ValueError) as exc:
        print(json.dumps({"valid": False, "issues": [
            {"code": "INPUT_INVALID", "skill_id": None, "message": str(exc)},
        ]}))
        return 2
    issues = validate_catalog(args.repo_root, contracts, args.core_api_version)
    print(json.dumps({"valid": not issues, "issues": issues}))
    return int(bool(issues))


if __name__ == "__main__":
    raise SystemExit(main())
