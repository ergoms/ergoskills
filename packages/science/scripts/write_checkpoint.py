"""Save a new manuscript revision and its verified continuation map."""

import argparse
from pathlib import Path
import re
import sys
import tempfile

from read_checkpoint import checkpoint_files, task_file, task_path


MAP_SEPARATOR = r"(?m)^<!-- ergoskills:updated-map -->\r?$"


def with_preserved_tail(body: str, original: str, heading: str | None) -> str:
    if heading is None:
        return body + "\n"
    pattern = r"(?m)^" + re.escape(heading) + r"\r?$"
    matches = list(re.finditer(pattern, original))
    if len(matches) != 1 or re.search(pattern, body):
        raise ValueError("The preserved heading must occur once in the old draft and be absent from the new body")
    return body + "\n\n" + original[matches[0].start():]


def publish(draft_path: Path, manuscript: str, map_path: Path, old_map: bytes, updated_map: str) -> None:
    staged = None
    created = False
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", newline="", dir=map_path.parent, delete=False,
        ) as stream:
            staged = Path(stream.name)
            stream.write(updated_map)
        with draft_path.open("x", encoding="utf-8", newline="") as stream:
            created = True
            stream.write(manuscript)
        if map_path.read_bytes() != old_map:
            raise ValueError("The working map changed during the save")
        staged.replace(map_path)
    except (OSError, ValueError):
        if created:
            draft_path.unlink()
        raise
    finally:
        if staged is not None:
            staged.unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("map", help="Task-relative path to the saved working map")
    parser.add_argument("new_draft", help="Task-relative path to the new manuscript file")
    parser.add_argument("--preserve-tail", help="Copy the old draft from this exact heading through the end")
    args = parser.parse_args()
    root = Path.cwd().resolve()
    sys.stdin.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        parts = re.split(MAP_SEPARATOR, sys.stdin.read())
        if len(parts) != 2 or not all(part.strip() for part in parts):
            raise ValueError("Supply the manuscript body and updated map separated by one updated-map marker")
        body, updated_map = (part.strip("\r\n") for part in parts)
        map_path = task_file(root, args.map)
        target = task_path(root, args.new_draft)
        old_map = map_path.read_bytes()
        current, _ = checkpoint_files(old_map.decode("utf-8-sig"))
        declared, sources = checkpoint_files(updated_map)
        if task_path(root, declared) != target:
            raise ValueError("The updated map must name the new draft")
        for source in sources:
            task_file(root, source)
        original = task_file(root, current).read_bytes().decode("utf-8-sig")
        manuscript = with_preserved_tail(body, original, args.preserve_tail)
        publish(target, manuscript, map_path, old_map, updated_map + "\n")
    except (OSError, ValueError) as error:
        print(f"Checkpoint write failed: {error}", file=sys.stderr)
        return 1
    previous_words = len(original.split())
    words = len(manuscript.split())
    reduction = f" ({100 * (1 - words / previous_words):.1f}% reduction)" if previous_words else ""
    print(f"Saved {args.new_draft} and {args.map}. Words: {previous_words} -> {words}{reduction}.")
    if args.preserve_tail:
        print(f"Preserved the previous text from {args.preserve_tail!r} through the end.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
