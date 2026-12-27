"""Write a one-sentence New Year's Day out-of-office reply to /output/entry.txt."""

import os

LINE = (
    "I'm out for New Year's Day, so this auto-reply will treat your email "
    "like my resolutions: full of promise today, quietly abandoned by Friday."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
