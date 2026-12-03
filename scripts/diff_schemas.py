#!/usr/bin/env python3
"""Write a unified diff between each schema and the previous version."""
import argparse
import difflib
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def normalized(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    return json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False).splitlines(keepends=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default=str(ROOT / "build" / "diffs"))
    parser.add_argument("--markdown", action="store_true",
                        help="Append the latest diff to $GITHUB_STEP_SUMMARY if set")
    args = parser.parse_args()

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    schemas = sorted(ROOT.glob("202*/*.json"))
    md = ["# Schema diffs\n"]

    pairs = list(zip(schemas, schemas[1:]))
    for i, (old, new) in enumerate(pairs):
        name = f"{old.parent.name}__{new.parent.name}.diff"
        diff = "".join(difflib.unified_diff(
            normalized(old), normalized(new),
            fromfile=str(old.relative_to(ROOT)), tofile=str(new.relative_to(ROOT)),
        ))
        (out / name).write_text(diff, encoding="utf-8")
        print(f"{name}: {len(diff.splitlines())} diff lines")
        if i == len(pairs) - 1:  # markdown summary: latest version only
            md.append(f"## {old.parent.name} → {new.parent.name}\n\n```diff\n{diff or '(no changes)'}\n```\n")

    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if args.markdown and summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write("\n".join(md))


if __name__ == "__main__":
    main()
