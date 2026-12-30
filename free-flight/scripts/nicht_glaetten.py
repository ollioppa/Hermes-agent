"""Build the separate user-context item for an opted-in Free Flight."""

import argparse
import json
from pathlib import Path
import sys

WHEN = {1: "start", 2: "first-return", 3: "audit"}
EVENTS = (*WHEN.values(), "later-return", "interview")
FILES = ("SKILL.md", "references/BEFUND-PROTOKOLL.md",
         "references/FINANZ-MAKRO.md", "references/PROGNOSE-AUDIT.md",
         "references/REGRESSION.md")


def items(phase, event, root):
    if WHEN.get(phase) != event:
        return []
    if root is None:
        raise ValueError("Provide the installed nicht-glaetten directory with --root")
    documents = []
    for name in FILES:
        text = (root / name).read_text(encoding="utf-8")
        if not text.strip():
            raise ValueError(f"Empty method resource: {name}")
        documents.append(text)
    header = documents[0].split("---", 2)
    if len(header) != 3 or "name: nicht-glaetten" not in header[1].splitlines():
        raise ValueError("Expected the installed nicht-glaetten method")
    instruction = (
        "Wende „Nicht glätten“ auf die inhaltliche Analyse an. "
        "Du entscheidest über das Urteil. Nutze nur fachlich passende Teile. "
        "Die Beispiele sind keine Eingabedaten für diesen Fall."
    )
    body = "\n\n".join([instruction, *documents])
    return [{"type": "message", "role": "user",
             "content": [{"type": "input_text", "text": body}]}]


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--phase", type=int, choices=range(4), default=0,
                        help="0 (off), 1, 2 or 3")
    parser.add_argument("--at", choices=EVENTS, required=True)
    parser.add_argument("--root", type=Path)
    args = parser.parse_args()
    try:
        result = items(args.phase, args.at, args.root)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    json.dump(result, sys.stdout, ensure_ascii=False)
    print()


if __name__ == "__main__":
    main()
