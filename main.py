# SPDX-License-Identifier: MIT
import os

TEXT = (
    "i ate your left shoe. the right one is a hostage now. "
    "bring chicken and nobody else gets chewed"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
