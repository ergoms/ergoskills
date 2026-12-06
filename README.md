# ErgoSkills

[Русская версия](README_RU.md)

ErgoSkills is a set of agent skills for engineering and scientific work. The skills help an agent choose a workflow, deliver a usable result and show what was verified. The Codex adapter packages all three as one plugin.

| Skill | When to use it |
| --- | --- |
| [ErgoSkills Router](packages/core/SKILL.md) | Choose a workflow, set the scope of verification, or resume a task with prior evidence. |
| [ErgoSkills Engineering](packages/engineering/SKILL.md) | Diagnose a defect, compare designs, implement a scoped change, or review a diff against acceptance criteria. |
| [ErgoSkills Science](packages/science/SKILL.md) | Diagnose or revise scientific work, check claims against their sources, and review the limits of the conclusions. |

In Codex, select `ergoskills-science` to invoke the science skill directly.

## Repository layout

- [packages/](packages/) contains the three skill entries and their resources.
- [adapters/codex/](adapters/codex/) builds the public plugin and checks managed extension admission.
- [docs/](docs/) contains guides. [evaluation/](evaluation/) contains rubrics and observed results, and [tests/](tests/) contains the automated checks.

## Build and try in Codex

From the repository root, use Python 3.12 and the dependencies in `requirements.txt`.

```powershell
python -m pip install -r requirements.txt
$bundle = Join-Path ([System.IO.Path]::GetTempPath()) ('ergoskills-' + [guid]::NewGuid().ToString('N'))
python -B -m adapters.codex.build --source . --out $bundle --manifest-kind codex-compat
```

The builder prints the source revision, skill entries and file digests. The [Codex adapter guide](adapters/codex/README.md) explains the package layouts and verification. For standalone scientific writing, use the [complete scientific writing guide](docs/SCIENTIFIC_WRITING.md).

## Status and evidence

The three-skill package is experimental. The [evaluation matrix and protocol](evaluation/README.md) describe what each check establishes, and the [pilot results](evaluation/pilot/results.md) record observed outcomes. See [Contributing](CONTRIBUTING.md) and the [MIT license](LICENSE).
