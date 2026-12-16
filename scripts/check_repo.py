"""Fail if the study guide has broken links, chat leftovers or lopsided quiz keys.

Run from anywhere: python scripts/check_repo.py
"""
import collections
import pathlib
import re
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
LINK = re.compile(r"\]\(<?([^)\s>]+)>?\)")
LEFTOVERS = {
    "chat tag on a code fence": re.compile(r'^\s*```\w+ id="', re.M),
    "external chat image": re.compile(r"images\.openai\.com"),
}
ANSWER = re.compile(r"</summary>\s*([A-D])\b")
MAX_SHARE = 0.5  # no single letter may answer more than half of a quiz


def check_file(path: pathlib.Path) -> list[str]:
    name = path.relative_to(ROOT).as_posix()
    text = path.read_text(encoding="utf-8-sig")
    errors = []

    for target in LINK.findall(text):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        local = urllib.parse.unquote(target.split("#")[0])
        if not (path.parent / local).exists():
            errors.append(f"{name}: broken link -> {target}")

    for label, pattern in LEFTOVERS.items():
        if pattern.search(text):
            errors.append(f"{name}: {label}")

    answers = ANSWER.findall(text) if path.parent.name == "mock-tests" else []
    if answers:
        letter, count = collections.Counter(answers).most_common(1)[0]
        if count / len(answers) > MAX_SHARE:
            errors.append(f"{name}: {letter} answers {count} of {len(answers)} questions")

    return errors


def main() -> int:
    files = sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts)
    errors = [error for path in files for error in check_file(path)]
    for error in errors:
        print(error)
    print(f"Checked {len(files)} Markdown files, {len(errors)} problem(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
