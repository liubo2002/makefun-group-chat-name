"""Name the Group Chat Between You and the Judge AI.

The program writes a single name to /output/entry.txt: a
funny group chat name, at most 140 characters, for the chat
between the entrant and the make.fun judge AI that scores
these contests.

The judge weighs, most important first: it is a single short
funny group chat name for that chat; it lands a real joke on
first read; it sounds like a name someone would actually set,
with group-chat-title rhythm rather than a slogan's; it is
fresh, not a stock AI gag; and it reads cleanly with no
explanation needed.

The name casts every pairwise heat as an A/B test run on
the entrant's dignity: two variants enter, one verdict
leaves, and the dignity is the metric being measured. The
A/B labels are this judge's own machinery, so the joke
could title no other chat.
"""

import os
import sys

# One name, at most 140 characters: the entrant's dignity
# as the metric of the judge's A/B test.
LINE = "A/B testing my dignity"

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def main() -> int:
    """Write LINE to OUTPUT_PATH, exactly as it stands."""
    text = LINE.strip()
    if not text:
        print("error: line is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: line is {len(text)} characters, "
            f"over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in text:
        print(
            "error: line must be a single line, not several",
            file=sys.stderr,
        )
        return 1
    # The brief asks for a name someone would actually set:
    # group chat titles do not end sentences, so refuse a
    # text that closes with a full stop like a caption would.
    if text.endswith("."):
        print(
            "error: name ends with a full stop, so it reads "
            "as a sentence rather than a chat title",
            file=sys.stderr,
        )
        return 1
    # The grader reads /output/entry.txt, so create its folder
    # when the sandbox does not provide one yet.
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    # No trailing newline: the file is the line, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Keep the artifact world-readable whatever umask the
    # sandbox started with, so the gate scorer can always read it.
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
