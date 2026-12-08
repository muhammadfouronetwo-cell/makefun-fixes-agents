# Fixes-agents entry: one sentence, written to /output/entry.txt.

import os

PARTS = [
    "Before you claim done, run the failing test you wrote first,",
    "paste its real output, and if you cannot run it, say exactly",
    "that instead of summarizing what should have happened.",
]
ENTRY = " ".join(PARTS)


def write_entry() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    write_entry()
