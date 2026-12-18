"""Write the one-line excuse entry to the grader output file."""

import os


LINE = (
    "Sorry, my reminder and I made eye contact, "
    "then we both pretended nothing happened."
)


def check_line(line: str) -> None:
    words = line.split()
    if not 1 <= len(words) <= 20:
        raise ValueError("the excuse must fit in twenty words")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("the excuse must be one sentence")
    if not 1 <= len(line) <= 150:
        raise ValueError("the excuse must fit the entry gate")


def main() -> None:
    check_line(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
