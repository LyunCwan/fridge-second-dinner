"""Your Fridge's Funniest One-Line Complaint: one line.

Push v3 after round2 1,221/3,232, final 29 Dec 03:05 WIB: streaming-service gag was flat; midnight leftover audition with uncast chicken is a fresher fridge-voice complaint.
"""

import os

TEXT = "Stop auditioning the leftovers at midnight — the chicken has performed six times tonight and still hasn't been cast."
# gate: one line, verified locally 116/280 chars


def main() -> None:
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
