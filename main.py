# Restart Required to Update: The Honest One-Line Popup
#
# Candidates drafted for this entry (judged on wit, timing, painful realism):
#  1. "Update ready. We could have asked during lunch, but where's the drama?
#      Save nothing, trust us, restart now - your 40 tabs had a good run."
#  2. "Hi, it's your computer. I know you're mid-presentation, but I've decided
#      now is when I learn one (1) new font. Restarting unless you beg."
#  3. "Restart required: this update fixes a bug you've never met, adds one
#      font you'll never use, and will take '4 minutes'. Your unsaved tabs
#      have been noted. [Restart] [Beg for 10 more minutes]"
#  4. "Restart required to install updates. Yes, again. No, we won't say what
#      changed. Your unsaved work will be mourned appropriately."
#
# Pick: candidate 3, tightened in a second pass - "(again)" for the weekly
# recurrence sting, and the buttons trimmed so the line lands faster. The most
# specific option (unmet bug, unused font, the lying '4 minutes' estimate,
# unsaved tabs) with the popup's own buttons as the punchline. It reads like
# the real dialog, just finally telling the truth.

import os

LINE = (
    "Restart required (again): this update fixes a bug you've never met, "
    "adds one font you'll never use, and will take '4 minutes'. Your "
    "unsaved tabs have been noted. [Restart] [Beg for 10 minutes]"
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
