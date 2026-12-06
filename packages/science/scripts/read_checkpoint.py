"""Read a manuscript checkpoint and its explicitly listed UTF-8 files."""

import argparse
import json
from pathlib import Path, PureWindowsPath
import sys


PREFIX = "<!-- ergoskills:checkpoint "
SUFFIX = " -->"


def task_path(root: Path, name: str) -> Path:
    if not isinstance(name, str) or not name.strip() or PureWindowsPath(name).anchor or Path(name).anchor:
        raise ValueError(f"Expected a task-relative file path, got {name!r}")
    path = (root / name).resolve()
    if not path.is_relative_to(root):
        raise ValueError(f"The path must stay inside the task workspace: {name!r}")
    return path


def task_file(root: Path, name: str) -> Path:
    path = task_path(root, name)
    if not path.is_file():
        raise ValueError(f"Expected a regular file: {name!r}")
    return path


def checkpoint_files(map_text: str) -> tuple[str, list[str]]:
    declarations = [line.strip() for line in map_text.splitlines() if line.strip().startswith(PREFIX)]
    if len(declarations) != 1 or not declarations[0].endswith(SUFFIX):
        raise ValueError("The map needs one checkpoint declaration on a single line")
    declaration = json.loads(declarations[0][len(PREFIX):-len(SUFFIX)])
    if not isinstance(declaration, dict) or "draft" not in declaration or not isinstance(declaration.get("sources"), list):
        raise ValueError("The checkpoint declaration needs a draft path and a list of source paths")
    return declaration["draft"], declaration["sources"]


def checkpoint_text(root: Path, map_name: str) -> str:
    map_path = task_file(root, map_name)
    map_text = map_path.read_text(encoding="utf-8-sig")
    draft, sources = checkpoint_files(map_text)
    paths = dict.fromkeys(task_file(root, name) for name in [draft, *sources])
    contents = {map_path: map_text}
    for path in paths:
        if path not in contents:
            contents[path] = path.read_text(encoding="utf-8-sig")
    sections = [
        f"=== {path.relative_to(root).as_posix()} ===\n" + text.rstrip("\n")
        for path, text in contents.items()
    ]
    return "\n\n".join([*sections, "=== End checkpoint ==="])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("map", help="Task-relative path to the saved working map")
    args = parser.parse_args()
    try:
        contents = checkpoint_text(Path.cwd().resolve(), args.map)
    except (OSError, ValueError) as error:
        print(f"Checkpoint read failed: {error}", file=sys.stderr)
        return 1
    sys.stdout.reconfigure(encoding="utf-8")
    print(contents)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
