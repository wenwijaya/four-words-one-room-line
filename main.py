"""Four Words, One Room: The Line You Said Out Loud.

Writes one line of direct speech a person said out loud in a room and
immediately regretted, with at most one sentence of context before it,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic, no network, no model calls.
"""

import os
import sys

ENTRY = (
    "The boss asked for ideas on my first day. "
    'I blurted, "Fire half of us, then? I mean\u2014 sorry, forget it."'
)

MAX_CHARS = 140


def write_entry(text):
    """Write the validated entry text; returns its character count."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be 1-140 characters, got %d" % len(text)
        )
    if text != text.strip() or not text:
        raise ValueError("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.getcwd(), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(out_path, 0o644)
    return out_path, len(text)


def main():
    try:
        out_path, count = write_entry(ENTRY.strip())
        print("wrote %s (%d chars)" % (out_path, count))
    except Exception as exc:  # noqa: BLE001 - exit 0 even if rendering throws
        sys.stderr.write("error: %s\n" % exc)
        try:
            write_entry(ENTRY.strip())
        except Exception:  # noqa: BLE001 - nothing more we can do
            pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
