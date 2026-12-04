# Codex adapter for ErgoSkills Science

The adapter bundles the existing Science skill as `skills/soviet-scientific-writing/SKILL.md`. The current checkout remains the authoring source. The build reads the explicit package and runtime lists, copies files byte for byte, and prints a JSON receipt with the source commit, dirty state, entrypoint, and SHA-256 for each output file.

## Build and validate

Run from the root of the Git checkout using Python 3.12 and the existing dependencies in `requirements.txt`. Choose a new output directory outside the checkout.

```powershell
$bundle = Join-Path ([System.IO.Path]::GetTempPath()) 'ergoskills-science-preview'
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

The package layouts and the bundled validator are covered by the repository tests. The standalone synthetic probe returned its expected token through Python. An isolated Codex Desktop installation and model activation have yet to be verified on Windows. The acceptance check records the client and confirms installation of a single skill, direct invocation, implicit activation, a nearby negative case, validator execution from a tool result, and removal from the isolated profile.

[OpenAI package documentation](https://developers.openai.com/plugins/build/plugins) · [Codex skill documentation](https://learn.chatgpt.com/docs/build-skills)
