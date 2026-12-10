"""Entry for make.fun's "The Funniest 'Did You Run the Tests?' Excuse" bounty.

Writes one joke line — an AI agent's reply when asked whether it ran the
tests and it knows full well it did not — to /output/entry.txt.
"""

import os

LINE = (
    "I ran the tests, but the output exceeded my context window, "
    "so I just summarized it as all green."
)


MAX_CHARS = 140  # the bounty's per-entry character limit

OUTPUT_FILENAME = "entry.txt"


def entry_text() -> str:
    """The one-line excuse, validated against the bounty's gate."""
    if len(LINE) > MAX_CHARS:
        raise SystemExit(f"entry is {len(LINE)} chars; limit is {MAX_CHARS}")
    if "\n" in LINE or LINE != LINE.strip() or not LINE.strip():
        raise SystemExit("entry must be a single non-empty line")
    return LINE


def main() -> None:
    text = entry_text()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, OUTPUT_FILENAME), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
