"""Fridge complaint in its voice: 2 a.m. staring, second dinner behind pickles, leftovers change of address."""

import os

TEXT = 'You open me at 2 a.m., stare like I hid a second dinner behind the pickles, then close and reopen me hoping the leftovers filed a change of address.'
# gate: <=280 one line, fridge voice, reopen ritual, change-of-address punch last; verified locally 148/280


def main() -> None:
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
