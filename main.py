"""Write the pillow's one-line complaint about its owner.

The joke stacks three grievances only a pillow can carry -- being
punched flat at midnight, flipped over in the hunt for the cold
side, and drooled through on the warm side -- then lands on the
unfair blame for the owner's sore neck: a pillow is not a
chiropractor, however many years it has held that head up.
"""

import os

COMPLAINT = (
    "You punch me flat, flip me for the cold side, drool through "
    "the warm one, then blame me for your neck — I'm a pillow, "
    "not your chiropractor."
)


def write_complaint():
    candidates = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    last_error = None
    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(COMPLAINT + "\n")
            return path
        except OSError as error:
            last_error = error
    raise last_error


def self_check():
    # The sealed gate wants UTF-8 text of 1 to 160 characters.
    assert 1 <= len(COMPLAINT) <= 160, len(COMPLAINT)
    assert COMPLAINT.endswith(".")
    assert COMPLAINT.count(".") == 1, "complaint must be one sentence"
    assert "\n" not in COMPLAINT
    assert "http" not in COMPLAINT and "@" not in COMPLAINT


def main():
    self_check()
    path = write_complaint()
    print(f"Wrote {len(COMPLAINT)} chars to {path}:")
    print(COMPLAINT)


if __name__ == "__main__":
    main()
