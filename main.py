"""One Line to Your Past Self Before That Trade.

Writes exactly one line to ``<MAKEFUN_OUTPUT_DIR>/entry.txt`` — a message
to the author's past self moments before a specific trade: a 3 a.m.
20x leveraged long on PEPE, egged on by a Telegram stranger, with the
red candle already printing and rent due on Tuesday.

Standard library only. Deterministic, no network, no randomness.
"""

import os

LINE = (
    "It's 3 a.m. and you're about to 20x-long PEPE at $0.000012 because "
    "a Telegram stranger said 'send it' \u2014 close the app, the candle "
    "is already red, and rent is due on Tuesday."
)


def validate(text: str) -> None:
    """Check the entry text against the competition gate."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"line must be 1-280 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if text != text.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if any(ord(ch) < 32 and ch != "\n" for ch in text):
        raise ValueError("line must not contain control characters")
    if text.count("\n") != 0:
        raise ValueError("line must be exactly one line")
    # Round-trip through UTF-8 to prove it encodes cleanly.
    text.encode("utf-8")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Re-read the written file and re-validate it.
    with open(path, "rb") as fh:
        raw = fh.read()
    written = raw.decode("utf-8")
    if not written.endswith("\n") or written.endswith("\n\n"):
        raise ValueError("file must end with exactly one trailing newline")
    validate(written.rstrip("\n"))
    if written != LINE + "\n":
        raise ValueError("written file does not match the line exactly")


if __name__ == "__main__":
    main()
