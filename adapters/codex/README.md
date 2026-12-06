# Codex adapter for ErgoSkills

The public bundle exposes `ergoskills-router`, `ergoskills-engineering`, and `ergoskills-science` as direct entries.
The build validates the public catalog and reads explicit runtime allowlists. It inserts
`packages/core/shared-policy.md` once immediately after each entry's frontmatter and
preserves the rest of the authored entry. Other runtime files are copied byte for byte.
The receipt records the source commit, dirty state, entrypoints, and SHA-256 for each output file.

## Build and validate

Run from the root of the Git checkout using Python 3.12 and the existing dependencies in `requirements.txt`. Choose a new output directory outside the checkout.

```powershell
$bundle = Join-Path ([System.IO.Path]::GetTempPath()) 'ergoskills-preview'
python -B -m adapters.codex.build --source . --out $bundle --manifest-kind portable
```

The `portable` layout has a root `plugin.json` and a `skills/` directory. For a client that requires the Codex compatibility layout, pass `--manifest-kind codex-compat` and choose another new output directory. That layout has a `.codex-plugin/plugin.json` manifest pointing at `./skills/`.

Run the packaged validator from the skill directory.

```powershell
Push-Location (Join-Path $bundle 'skills/ergoskills-science')
try {
    python -B scripts/validate_claims.py claims.yaml --schema schemas/claims.schema.json --json
} finally {
    Pop-Location
}
```

In a source checkout, run the same validator command from [packages/science/](../../packages/science/). Build receipts with `source_dirty: true` identify development packages. The build rejects a change of source revision while reading the inputs. Record a clean, pinned revision when gathering release evidence.

## Desktop acceptance

The package layouts, Core entry policy, resume resources and bundled Claim Registry validator are covered by the repository tests. The standalone synthetic probe returned its expected token through Python. An isolated Codex Desktop installation and model activation have yet to be verified on Windows. The acceptance check records the client and confirms one active copy of each entry, direct invocation, implicit activation, a nearby negative case, routing and resume behavior, validator execution from a tool result, and removal from the isolated profile. Core and Engineering prompts and their separate rubrics are in the repository's `evaluation/` tree.

[OpenAI package documentation](https://developers.openai.com/plugins/build/plugins) · [Codex skill documentation](https://learn.chatgpt.com/docs/build-skills)

## Managed private extensions

Keep private package sources, approved profiles, and observed catalogs in the managed workspace. Each extension is a separate package using the standard `skills/<name>/SKILL.md` layout and one of the two supported manifest layouts. Its root `ergoskills.extension.json` declares the extension ID, source, supported Core API range and relative skill contract files. The [synthetic package](../../evaluation/cases/extensions/fixtures/synthetic-notes/) shows the format.

Review the package's origin, license, skill contracts, capabilities, executable resources and intended data use. Inspect the reviewed local directory to obtain its identities and digest.

```powershell
python -B -m adapters.codex.profile inspect --extension $extension
```

Record an explicit project grant in a profile JSON file.

```json
{
  "schema_version": 1,
  "active_skill_ids": ["ergoskills.core", "ergoskills.engineering", "ergoskills.science.scientific-writing"],
  "extensions": [
    {
      "id": "example.synthetic-notes",
      "package_name": "ergoskills-synthetic-notes",
      "source": "https://example.test/ergoskills/synthetic-notes",
      "sha256": "<reviewed snapshot SHA-256>",
      "skill_ids": ["example.synthetic-notes.reminder"],
      "core_api": {"min_inclusive": "0.1.0", "max_exclusive": "0.2.0"}
    }
  ]
}
```

A grant pins a 64-character lowercase SHA-256 digest, a full lowercase Git commit ID through `revision`, or both. A tag is an optional label. When both pins are declared, both must match. The digest hashes the UTF-8 compact JSON object of sorted package-relative file paths and their lowercase SHA-256 values, using ASCII JSON escaping and no final newline. The snapshot excludes the root `.git` metadata and includes every other file. Use `--verify-revision` only with a trusted, curator-managed checkout, whose local Git metadata is part of the trust boundary. The checker verifies the actual HEAD and origin, commit and tree object hashes, and the raw bytes of every tracked Git file. Use a curator-approved digest for snapshots supplied externally or built with transformed files.

Check the package immediately before attachment. `$installedCatalog` is a JSON array from the current managed profile, containing each already active skill's `id`, frontmatter `name` and `version`. Capture all already active skills for this check, with `package_name` where package-name collisions also need to be checked. Set `active_skill_ids` to compare that inventory with an approved managed set. A profile without that field checks candidate admission and collisions against the supplied inventory. For a check of an already attached extension, verify the specific active instance and observe its bytes separately. Keep every other active instance in the catalog so duplicates are detected.

```powershell
python -B -m adapters.codex.profile check --extension $extension --profile $profile --installed-catalog $installedCatalog --core-api-version 0.1.0
```

Pass `--verify-revision` for a revision-pinned grant. The check returns JSON and exits with 0 for an eligible package, 1 for an admission failure, or 2 for an unreadable or malformed input. The Python `admit_extension` interface accepts independently observed metadata from the inspector. Use the same reviewed snapshot when attaching the package. Review non-skill activation surfaces, such as hooks and tool connectors, in the client before attachment. Attachment, detachment, tool access and enforcement remain operations of the client and sandbox. The preflight reads local data and the public builder uses only its explicit public recipe.

The [managed profile case](../../evaluation/cases/extensions/managed-profile.md) defines the client checks, including capture and comparison of the original profile before and after the synthetic extension is attached.
