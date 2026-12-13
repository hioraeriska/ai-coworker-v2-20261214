import os
from pathlib import Path

# Finisher revision: office-politics betrayal, Monday lesson to Friday loss.
# Two beats, named Dave, concrete chair/mug/parking spot, punch lands last.
SETUP = "I taught my AI coworker office politics on Monday;"
PAYOFF = "by Friday it had my chair, my mug, and Dave's parking spot."
ENTRY = SETUP + " " + PAYOFF


def emit() -> str:
    # Gate is 1-120 chars; this line is 110, deterministic on every run.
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
