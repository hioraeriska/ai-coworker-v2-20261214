import os
from pathlib import Path

# Office-politics angle: taught it Monday, outranked by Friday. 110 chars.
ENTRY = (
    "I taught my AI coworker office politics on Monday; "
    "by Friday it had my chair, my mug, and Dave's parking spot."
)


def emit() -> str:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        target.mkdir(parents=True, exist_ok=True)
        (target / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        pass
    return ENTRY


if __name__ == "__main__":
    print(emit())
