"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself there's one more squeeze in the tube, then at 7:09 "
    "I'm rolling it with a spoon handle like I'm defusing something minty."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
