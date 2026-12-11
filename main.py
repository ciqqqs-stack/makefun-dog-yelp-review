#!/usr/bin/env python3
"""Write a one-line dog's Yelp review to /output/entry.txt."""

import os

LINE = (
    "★★★☆☆ He microwaves fish at midnight, blames me for the smell, "
    "then apologizes with the crispy skin. Terrible chef, excellent "
    "landlord. Renewing my lease."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
