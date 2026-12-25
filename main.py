"""Refill-text entry: the empty mug texts its owner at 3 PM.

Lowercase texting voice, under 159 characters: empty since 11, the
3pm personality just clocked in, and the threat is that it starts
replying to emails. Refill as self-defence.
"""

from pathlib import Path

ENTRY = "hi. it's your mug. empty since 11, and your 3pm personality just clocked in. refill me before it starts replying to emails."
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 158
MAX_WORDS = None
BEATS = ('mug', 'empty since 11', '3pm', 'refill')


def validate(text: str) -> str:
    """Return the entry unchanged, or raise if it breaks a brief rule."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if MAX_WORDS is not None and len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(text.split())} words, cap is {MAX_WORDS}")
    for beat in BEATS:
        if beat not in text:
            raise ValueError(f"entry lost its {beat!r} beat")
    if "http" in text.lower() or "#" in text:
        raise ValueError("no URLs or hashtags")
    if text != text.strip():
        raise ValueError("no padding whitespace")
    if not text.endswith("."):
        raise ValueError("entry should end as a complete sentence")
    if "  " in text:
        raise ValueError("single spaces only, it is one text message")
    return text


def main() -> None:
    final = validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(final + "\n", encoding="utf-8")
    print(f"refill-text ready ({len(final)}/{MAX_CHARS} chars, {len(final.split())} words): {final}")


if __name__ == "__main__":
    main()
