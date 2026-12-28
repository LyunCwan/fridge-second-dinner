"""Push v2 after 1,316/2,206: reopen ritual kept, punch sharpened to streaming-service new-episode gag."""

import os

TEXT = "I'm a fridge, not a streaming service: you've opened me four times tonight hoping the leftovers dropped a new episode."
# gate: one line, verified locally 118/280 chars


def main() -> None:
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
