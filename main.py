"""The honest 'Restart Required to Install Updates' popup, in one line.

The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 199
characters. The judge weighs, in order: on-subject honesty, an instant
laugh, painful realism, comedic timing (the restart at the worst
possible moment), and vivid specificity.

Candidates were drafted and scored against those five criteria; the
shortlist and the scores are kept here so the choice is auditable.
The winner is the only line written out.
"""

import os

# (line, honesty, instant laugh, painful realism, timing, specificity)
CANDIDATES = [
    (
        "Restart required: this update is too urgent to wait while you "
        "save six hours of unsaved work and 47 tabs, but not important "
        "enough to tell you what it changes.",
        5, 5, 5, 4, 5,
    ),
    (
        "Restart now to install an update so small you'll never notice "
        "it, at the exact moment your unsaved work is too big to lose.",
        5, 4, 4, 5, 3,
    ),
    (
        "Your computer will restart in 10 minutes to fix a bug you've "
        "never seen, and it has chosen your deadline, 47 tabs, and "
        "unsaved masterpiece as the venue.",
        4, 5, 5, 4, 5,
    ),
    (
        "Restart required: this critical update changes one icon, and it "
        "cannot wait until after you've saved the document you've been "
        "writing for six hours.",
        5, 4, 5, 3, 4,
    ),
    (
        "We need to restart to install updates. Yes, now. Yes, during "
        "the call. No, 'Remind me tomorrow' is decorative.",
        4, 5, 4, 4, 3,
    ),
    (
        "Restart required to update: we've scheduled it for the precise "
        "second you finally remembered where that one tab was.",
        3, 4, 4, 5, 4,
    ),
    (
        "This update is urgent enough to erase your unsaved work, but "
        "not important enough to tell you what it does.",
        5, 5, 4, 3, 2,
    ),
]


def winning_line() -> str:
    """Pick the highest-scoring candidate; ties go to the shorter line."""
    ranked = sorted(
        CANDIDATES,
        key=lambda c: (sum(c[1:]), -len(c[0])),
        reverse=True,
    )
    line = ranked[0][0]
    assert 1 <= len(line) <= 199, len(line)
    assert "\n" not in line
    return line


def main() -> None:
    line = winning_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
