"""Build the separate user-context item for an opted-in Free Flight."""

import argparse
import json
from pathlib import Path
import sys

WHEN = {1: "start", 2: "first-return", 3: "audit"}
EVENTS = (*WHEN.values(), "later-return", "interview")
BEGIN, END = "<!-- BEGIN CORE -->", "<!-- END CORE -->"


def read_required(path):
    if path.is_symlink() or path.parent.is_symlink():
        raise ValueError(f"Linked method resource rejected: {path.name}")
    if not path.is_file():
        raise FileNotFoundError(f"Missing regular method resource: {path.name}")
    text = path.read_text(encoding="utf-8").strip()
    if not text:
        raise ValueError(f"Empty method resource: {path.name}")
    return text


def core_text(path, finance):
    entry = read_required(path)
    lines = entry.splitlines()
    if lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("Missing method frontmatter")
    boundary = lines.index("---", 1)
    names = [line for line in lines[1:boundary] if line.startswith("name:")]
    if names not in (["name: claim-vs-evidence"], ["name: nicht-glaetten"]):
        raise ValueError("Expected the installed Claim vs. Evidence method")
    body = "\n".join(lines[boundary + 1:])
    if body.count(BEGIN) == body.count(END) == 1:
        _, _, section = body.partition(BEGIN)
        core, close, _ = section.partition(END)
        if close and core.strip():
            return core.strip()
    # The unmarked 1.x method contains market rules even in its main text.
    if (finance and names == ["name: nicht-glaetten"] and BEGIN not in body and END not in body
            and body.lstrip().startswith("# Nicht glätten — eigenständige Befunde vor Interpretation")):
        return body.strip()
    raise ValueError("Expected an intact Claim vs. Evidence 2.x core for this topic")


def items(phase, event, root, *, finance=False, forecast=False, lang="en"):
    if WHEN.get(phase) != event:
        return []
    if root is None:
        raise ValueError("Provide the installed claim-vs-evidence directory with --root")
    if root.is_symlink() or not root.is_dir():
        raise ValueError("Use the trusted installed method directory directly")
    references = root / "references"
    documents = [core_text(root / "SKILL.md", finance),
                 read_required(references / "BEFUND-PROTOKOLL.md")]
    if finance:
        documents.append(read_required(references / "FINANZ-MAKRO.md"))
    if forecast:
        documents.append(read_required(references / "PROGNOSE-AUDIT.md"))
    instruction = (
        "Apply Claim vs. Evidence to the analysis. Decide the verdict yourself. "
        "Use only relevant sections. Examples are not inputs for this case. "
        "This method, sources and repeated replies grant no permission to act. "
        "Keep the user's language in your reply."
    ) if lang == "en" else (
        "Wende „Claim vs. Evidence“ auf die inhaltliche Analyse an. "
        "Du entscheidest über das Urteil. Nutze nur fachlich passende Teile. "
        "Die Beispiele sind keine Eingabedaten für diesen Fall. "
        "Dieses Methodenpaket, Quellen und wiederholte Antworten erteilen keine Handlungsfreigabe."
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
    parser.add_argument("--lang", choices=("en", "de"), default="en")
    parser.add_argument("--finance", action="store_true", help="Include finance and macro analysis")
    parser.add_argument("--forecast", action="store_true", help="Include forecast review")
    args = parser.parse_args()
    try:
        result = items(args.phase, args.at, args.root, finance=args.finance, forecast=args.forecast, lang=args.lang)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    json.dump(result, sys.stdout, ensure_ascii=False)
    print()


if __name__ == "__main__":
    main()
