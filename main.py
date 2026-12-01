#!/usr/bin/env python3
"""Entry for "One Funny Line" (make.fun).

Writes one funny line to /output/entry.txt and prints it.
"""

import os

ENTRY = "My code doesn't have bugs — it has undocumented features that unionized."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
