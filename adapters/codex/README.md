# Codex adapter for ErgoSkills

The public bundle exposes `ergoskills-router`, `ergoskills-engineering`, and `soviet-scientific-writing` as direct entries.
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
Push-Location (Join-Path $bundle 'skills/soviet-scientific-writing')
try {
    python -B scripts/validate_claims.py claims.yaml --schema schemas/claims.schema.json --json
} finally {
    Pop-Location
}
```

The standard checkout entrypoint uses the same command from the repository root. Build receipts with `source_dirty: true` identify development packages. The build rejects a change of source revision while reading the inputs. Record a clean, pinned revision when gathering release evidence.

## Desktop acceptance

The package layouts, Core entry policy, resume resources and bundled Claim Registry validator are covered by the repository tests. The standalone synthetic probe returned its expected token through Python. An isolated Codex Desktop installation and model activation have yet to be verified on Windows. The acceptance check records the client and confirms one active copy of each entry, direct invocation, implicit activation, a nearby negative case, routing and resume behavior, validator execution from a tool result, and removal from the isolated profile. Core and Engineering prompts and their separate rubrics are in the repository's `evaluation/` tree.

[OpenAI package documentation](https://developers.openai.com/plugins/build/plugins) · [Codex skill documentation](https://learn.chatgpt.com/docs/build-skills)
