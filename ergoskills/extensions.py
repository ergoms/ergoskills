"""Check a managed profile against independently observed extension metadata."""

from ._schemas import error_message, load_validator
from .contracts import VALIDATOR as SKILL_VALIDATOR
from .contracts import valid_version, validate_dependencies, version_matches


PROFILE_VALIDATOR = load_validator("profile.schema.json")


def profile_validator(definition: str):
    return PROFILE_VALIDATOR.evolve(schema={
        "$defs": PROFILE_VALIDATOR.schema["$defs"],
        "$ref": f"#/$defs/{definition}",
    })


OBSERVATION_VALIDATOR = profile_validator("observation")
INSTALLED_VALIDATOR = profile_validator("installed")


def admit_extension(
    profile: dict, extension: dict, installed_catalog: list[dict], core_api_version: str,
) -> list[dict]:
    """Return admission issues for a verified package observation and active catalog."""
    issues = []
    extension_id = extension.get("id") if isinstance(extension, dict) else None

    def issue(code, message, skill_id=None):
        issues.append({"code": code, "extension_id": extension_id, "skill_id": skill_id, "message": message})

    for validator, data, code in (
        (PROFILE_VALIDATOR, profile, "PROFILE_INVALID"),
        (OBSERVATION_VALIDATOR, extension, "EXTENSION_INVALID"),
        (INSTALLED_VALIDATOR, installed_catalog, "CATALOG_INVALID"),
    ):
        for error in validator.iter_errors(data):
            issue(code, error_message(error))
    if not valid_version(core_api_version):
        issue("CORE_API_MISMATCH", "Core API version must have the form major.minor.patch")
    if issues:
        return issues

    extensions = {grant["id"]: grant for grant in profile["extensions"]}
    if len(extensions) != len(profile["extensions"]):
        issue("PROFILE_INVALID", "Each extension ID needs one grant")
        return issues
    grant = extensions.get(extension_id)
    if grant is None:
        issue("EXTENSION_NOT_APPROVED", "The project has no grant for this extension")
        return issues

    if grant["source"] != extension["source"]:
        issue("SOURCE_MISMATCH", "The extension source differs from the project grant")
    if grant["package_name"] != extension["package_name"]:
        issue("PACKAGE_NAME_MISMATCH", "The Codex package name differs from the project grant")
    if any(entry.get("package_name") == extension["package_name"] for entry in installed_catalog):
        issue("DUPLICATE_PACKAGE", "The Codex package name is already present in the profile")
    if "active_skill_ids" in profile and set(profile["active_skill_ids"]) != {
        entry["id"] for entry in installed_catalog
    }:
        issue("ACTIVE_SET_MISMATCH", "The active skill IDs differ from the approved profile")
    for pin in ("revision", "sha256"):
        if pin in grant and grant[pin] != extension.get(pin):
            issue("PIN_MISMATCH", f"The observed {pin} differs from the project grant")
    for source, requirement in (("project grant", grant), ("extension", extension)):
        if not version_matches(core_api_version, requirement["core_api"]):
            issue("CORE_API_MISMATCH", f"Core API {core_api_version} is outside the {source} range")

    names = set()
    ids = set()
    installed_versions = {}
    contracts = {}

    def record_entry(skill_id, name):
        if skill_id in ids:
            issue("DUPLICATE_ID", "Skill ID occurs more than once in the profile", skill_id)
        if name.casefold() in names:
            issue("DUPLICATE_NAME", f"Skill name {name!r} occurs more than once in the profile", skill_id)
        ids.add(skill_id)
        names.add(name.casefold())

    for skill in installed_catalog:
        record_entry(skill["id"], skill["name"])
        installed_versions[skill["id"]] = skill["version"]
    for entry in extension["skills"]:
        contract = entry["contract"]
        errors = list(SKILL_VALIDATOR.iter_errors(contract))
        if errors:
            for error in errors:
                issue("EXTENSION_INVALID", error_message(error), contract.get("id"))
            continue
        skill_id = contract["id"]
        record_entry(skill_id, entry["name"])
        contracts[skill_id] = contract

    if set(grant["skill_ids"]) != set(contracts):
        issue("SKILL_SET_MISMATCH", "The observed skill IDs differ from the approved set")
    for dependency in validate_dependencies(contracts, core_api_version, installed_versions):
        issue(dependency["code"], dependency["message"], dependency["skill_id"])
    return issues
