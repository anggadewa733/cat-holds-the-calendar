"""Cat's Out-of-Office.

Writes the cat's one-line out-of-office auto-reply to
/output/entry.txt. The line was picked from 12 candidates by
pairwise self-judging against the published criteria: on-subject
cat auto-reply, genuinely funny, sounds like a cat, lands in one
line, fresh. Lever: cat-as-gatekeeper — the cat holds the chair
and the calendar, and the owner's return is conditional on a
feline tribute, instead of the stock dog/keyboard tropes.
"""

import os

LINE = (
    "Auto-reply: Marta's on vacation. I, her cat, hold her chair "
    "and calendar; all meetings denied, her return pending chicken."
)


MAX_CHARS = 200


def main() -> None:
    # Gate guard: UTF-8 text of 1 to 200 characters, not only
    # white space. The line sits at 122 chars, about 61% of the
    # cap — long enough for the setup, short enough to land.
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line is only white space"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
