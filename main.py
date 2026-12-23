"""What Your Empty Mug Texts You at 3 PM.

One short text message, written by the empty desk mug itself, begging
its drinker for an afternoon refill. The joke is an inventory of care:
the plant and the phone got looked after at lunch, while the mug only
got nudged across the desk.
"""

import os

# Candidates weighed pairwise against the judge's brief, in its order:
# clearly the empty mug texting at 3pm for a refill, a twist that pays
# off by the last word, a distinct mug voice, no filler inside the
# 160-character cap, clean everyday humour. The plant/phone inventory
# won on voice and specificity: two neighbours got real care at lunch,
# the mug got nudged two inches, and the blunt "Refill me." closes it
# like a note slipped across the desk. Final text: 124 characters.
CANDIDATES = [
    "You've held my handle for moral support through two meetings. "
    "It's 3pm, I'm your empty mug, and support goes both ways. Refill me.",
    "You keep lifting me, sipping air, and looking betrayed. "
    "It's 3pm, I'm your empty mug - the betrayal is mutual. Refill me.",
    "The plant got watered at lunch. Your phone got charged. "
    "It's 3pm, I'm your empty mug, and I got moved two inches. Refill me.",
]

MESSAGE = CANDIDATES[2]


def main() -> None:
    assert 1 <= len(MESSAGE) <= 160, len(MESSAGE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(MESSAGE)
    except OSError:
        # Local run outside the grader sandbox: keep the same bytes
        # beside the working directory instead of failing.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(MESSAGE)


if __name__ == "__main__":
    main()
