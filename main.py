#!/usr/bin/env python3
"""Write a reusable cold email formula to entry.txt (<=1000 chars)."""
import os
from pathlib import Path

FORMULA = """SUBJECT — pick one:
1. [Company]'s [trigger]: one idea
2. How [Peer] cut [pain] [metric: e.g. 40%]
3. [Name], still [manual task: e.g. chasing invoices]?
4. 15 min on [pain] this week?

EMAIL:
Hi [Name] — saw [trigger: e.g. your new location / 3 new hires / your post on X] at [Company], so [pain] likely lands on your team. Most [role]s say it eats [cost: e.g. 5 hrs/week].

[Product] helps [peer type: e.g. 40-person ops teams] [result: e.g. cut that follow-up by 40%] by [one-line how: e.g. auto-sending the reminders], no [big change: e.g. new system to learn].

Worth 15 minutes Thursday? Reply "yes" and I'll send the invite with two times to pick from.

Thanks,
[Your name] · [Title], [Your company]

FOLLOW-UP — day 3, same thread:
[Name], one useful bit either way: teams like yours fix [pain] first at [quick win: e.g. the reminder step], not the whole process. Want that step shown in 15 minutes? Reply "yes" — or "close" and I'll leave it there.
[Your name]"""


def main() -> None:
    assert 1 <= len(FORMULA) <= 1000, len(FORMULA)
    assert FORMULA.strip()
    for part in ("SUBJECT", "EMAIL", "FOLLOW-UP", 'Reply "yes"', '"close"'):
        assert part in FORMULA, part
    # Four distinct subject variants, numbered 1-4.
    for n in ("1. ", "2. ", "3. ", "4. "):
        assert n in FORMULA, n
    # Placeholders are explicit and carry fill-in examples.
    assert FORMULA.count("[") == FORMULA.count("]") >= 10
    assert FORMULA.count("e.g.") >= 4
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(FORMULA, encoding="utf-8")
    print(f"wrote {len(FORMULA)} chars to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
