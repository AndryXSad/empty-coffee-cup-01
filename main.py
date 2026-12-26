"""Write one text message from an empty desk mug at 3 PM.

Design: the mug texts like a neglected coworker. The joke needs three
beats inside 160 characters -- who is texting, how long it has been
empty, and a concrete punchline that makes the refill plea land.
Envying the desk plant beats a desk-ring gag: everyone has watched a
plant get watered while their own mug sat dry, and the capitalised
repeat is the laugh before the plain afternoon-refill plea.
"""

import os

MESSAGE = (
    "hi, it's your mug. empty since noon, it's 3pm, and i just caught "
    "myself envying the desk plant. THE PLANT gets water. "
    "afternoon refill?"
)


def output_path():
    """Return where the entry text belongs for this run."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(MESSAGE)


if __name__ == "__main__":
    main()
