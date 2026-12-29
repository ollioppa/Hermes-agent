"""Render already authorized contributions from a JSON array on stdin as offline HTML."""
import argparse
from html import escape
import json
import sys


LABELS = {
    "en": {
        "title": "Contributions", "conversation": "Conversation", "message": "Message",
        "answer": "Answer", "review": "Follow-up", "context": "Coordinator’s note",
        "hint": "To continue, quote any passage or give its number from this page in the original chat.",
    },
    "de": {
        "title": "Beiträge", "conversation": "Gespräch", "message": "Mitteilung",
        "answer": "Antwort", "review": "Nachbefragung", "context": "Hinweis der Koordination",
        "hint": "Zum Weiterfliegen im ursprünglichen Chat eine Stelle zitieren oder ihre Nummer auf dieser Seite nennen.",
    },
}

STYLE = """
*{box-sizing:border-box}
body{max-width:48rem;margin:auto;padding:1.2rem;background:#f6f5f0;color:#1b303a;
font:1.05rem/1.55 system-ui,sans-serif;overflow-wrap:anywhere}
h1{font:2rem Georgia,serif;margin:.5rem 0}
h2{font-size:1rem;margin:0 0 .8rem}
a{color:#145676;text-underline-offset:.2em}
article{background:white;margin:1.3rem 0;padding:1rem;border-radius:.5rem;scroll-margin:1rem}
article:target{outline:3px solid #185e88}
aside{padding:.75rem;background:#fff1cf;margin:0 0 1rem}
div{white-space:pre-wrap}
@media print{body{padding:0;background:white}h2,aside{break-after:avoid}}
"""


def unique_fields(pairs):
    row = dict(pairs)
    if len(row) != len(pairs):
        raise ValueError("duplicate field")
    return row


def plain(value):
    if not isinstance(value, str) or not value.strip() or "\0" in value:
        raise ValueError("expected nonempty text")
    return escape(value).replace("\r", "&#13;")


def entry(row, number, labels):
    required = {"conversation", "kind", "text"}
    if not isinstance(row, dict) or not required <= row.keys() <= required | {"context"}:
        raise ValueError("unexpected contribution fields")
    conversation, kind = row["conversation"], row["kind"]
    if type(conversation) is not int or conversation < 1:
        raise ValueError("expected a positive conversation number")
    if kind not in ("message", "answer", "review"):
        raise ValueError("unknown contribution kind")
    heading = f'{labels["conversation"]} {conversation} · {labels[kind]}'
    note = ""
    if "context" in row:
        note = f'<aside><b>{labels["context"]}</b><div dir="auto">{plain(row["context"])}</div></aside>'
    return (
        f'<article id="{number}"><h2><a href="#{number}">#{number}</a> · {heading}</h2>'
        f'{note}<div dir="auto">{plain(row["text"])}</div></article>'
    )


def render(rows, lang):
    if not isinstance(rows, list) or not rows:
        raise ValueError("expected an array with at least one contribution")
    labels = LABELS[lang]
    articles = "\n".join(entry(row, i, labels) for i, row in enumerate(rows, 1))
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Free Flight · {labels['title']}</title><style>{STYLE}</style></head>
<body><main><h1>Free Flight · {labels['title']}</h1><p>{labels['hint']}</p>
{articles}
</main></body></html>
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lang", choices=LABELS, default="en", help="language of page labels only")
    args = parser.parse_args()
    try:
        rows = json.load(sys.stdin.buffer, object_pairs_hook=unique_fields)
        page = render(rows, args.lang).encode("utf-8")
    except (ValueError, RecursionError):
        sys.exit("Invalid input. Supply only approved contributions in the documented format.")
    sys.stdout.buffer.write(page)


if __name__ == "__main__":
    main()
