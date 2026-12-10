"""Write one printer-excuse line to /output/entry.txt."""

import os

LINE = (
    "It printed 40 blank test pages perfectly, then smelled my deadline, "
    "updated its firmware, ran out of cyan, and jammed on the one page that mattered."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    for directory in ("/output", "./output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE)
            break
        except OSError:
            continue
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
