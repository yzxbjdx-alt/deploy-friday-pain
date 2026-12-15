"""Deploying on a Friday - make.fun one-line entry.

Writes the contest entry sentence to /output/entry.txt.
No third-party dependencies; standard library only.
"""

import os

ENTRY = (
    "Deployed at 4:47 Friday. "
    "By 5:03 my manager had renamed the incident channel after me."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
