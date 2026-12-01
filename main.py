"""Last Words at 1 Percent — make.fun entry.

Writes the phone's last words at 1% battery to ``entry.txt``.

The entry is a single line: the phone deletes its own alarm for tomorrow,
because even it knows it is not waking up. First-person phone voice, a
concrete phone detail (the alarm), and a punchline that needs no explaining.

Standard library only, no network, fully deterministic: the same constant
is written on every run.
"""

import os
import sys

ENTRY = "Deleting my own alarm for tomorrow \u2014 even I know I'm not waking up."

MAX_CHARS = 200


def output_path() -> str:
    """Resolve the output directory from the environment, defaulting to /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def validate(text: str) -> None:
    """Enforce the gate: one line, 1-200 characters, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the 200-character limit"
        )


def main() -> int:
    validate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    payload = ENTRY + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload.encode("utf-8"):
        raise RuntimeError("verification failed: entry.txt does not match ENTRY")
    print(f"wrote {len(ENTRY)}-character entry to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
