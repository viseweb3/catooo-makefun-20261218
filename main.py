"""Write the cat's out-of-office auto-reply to /output/entry.txt.

The joke is the cat taking the job seriously in exactly the wrong way:
meetings cancelled, naps mandatory, and urgent email dealt with by sitting
on it - a real cat behaviour, and a complete office policy in one line.
"""

import os

ENTRY = (
    "Out of office: my human is on vacation, so I am in charge. Meetings are "
    "cancelled, naps are mandatory, and all urgent emails will be sat on "
    "until they stop looking important."
)
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    assert ENTRY == ENTRY.strip(), "entry must not carry padding"
    assert "\n" not in ENTRY, "one line only"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
