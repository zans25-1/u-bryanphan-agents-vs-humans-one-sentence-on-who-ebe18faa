#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps - make.fun entry.

Writes exactly one sentence to /output/entry.txt: a side is taken (agents
win by the end of 2027) and a concrete reason is given - agents never get
bored of the thousand small polish tasks humans abandon halfway. The thesis
is perseverance at unglamorous polish, not speed or brilliance.
"""
import os
from pathlib import Path

# The sentence: direct answer (agents, by end of 2027) + concrete reason
# (they never tire of the polish work humans abandon). One sentence, inside
# the gate's 1-180. "Unglamorous polish jobs" names the work precisely:
# the thesis is perseverance at the work nobody wants, not speed.
LINE = (
    "By the end of 2027 agents will ship the better everyday apps, "
    "because they never tire of the thousand unglamorous polish jobs "
    "humans quietly abandon halfway."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-180 characters, not
    # only whitespace. Refuse to write anything that would fail it.
    assert "\n" not in LINE, "entry must be a single sentence"
    assert 1 <= len(LINE) <= 180, f"entry is {len(LINE)} chars, gate is 1-180"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE + "\n", encoding="utf-8")
    # The grader reads outputs as another user: files must be 0644.
    os.chmod(out_path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
