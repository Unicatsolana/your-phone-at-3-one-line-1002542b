"""Your Phone at 3%: one line from a dying phone.

Writes a single original sentence (110 characters, limit 140) to
/output/entry.txt. The joke: the phone spends its last power sending
the owner's favourite lie, "omw", while the owner is visibly still in
a towel. Petty, concrete, and the punchline lands in the back half.
"""

import os

LINE = (
    "At 3%, I'm spending my last power auto-replying 'omw' "
    "— you're still in a towel, so we both know that's a lie."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
