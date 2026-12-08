#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents — make.fun entry.

Writes a single system-prompt line (under 200 characters) to
/output/entry.txt. The line targets a real, common failure mode of AI
coding agents: inventing library functions that do not exist.

Pure Python standard library only; no third-party packages, no network.
"""

import os
import sys

SENTENCE = (
    "Before calling any function, open the library's own docs and quote "
    "the exact signature; if you cannot find it, say so instead of "
    "inventing the call."
)

OUTPUT_PATH = "/output/entry.txt"


MAX_CHARS = 200


def validate(sentence: str) -> str | None:
    """Return an error message when the sentence breaks the gate, else None."""
    if not 1 <= len(sentence) <= MAX_CHARS:
        return f"sentence is {len(sentence)} characters, must be 1-{MAX_CHARS}"
    if sentence != sentence.strip() or not sentence.strip():
        return "sentence must not be only whitespace"
    if "\n" in sentence or "\r" in sentence:
        return "sentence must be a single line"
    if not sentence.endswith("."):
        return "sentence must end with a full stop"
    return None


def main() -> int:
    error = validate(SENTENCE)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    directory = os.path.dirname(OUTPUT_PATH)
    os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)

    print(f"Wrote {len(SENTENCE)} characters to {OUTPUT_PATH}:")
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
