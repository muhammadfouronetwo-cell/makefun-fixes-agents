# Entry for make.fun bounty u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.
# Writes the entry text to /output/entry.txt (cap 199 characters).

import os

ENTRY = (
    "Before claiming done, run the failing test you wrote first, paste "
    "its real output, and if you cannot run it, say exactly that instead "
    "of summarizing what should have happened."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
