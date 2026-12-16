"""The 2024 TODO Alibi entry: one deadpan line from an AI agent.

Pure standard library, no network. Writes exactly one line to
/output/entry.txt (falling back to ./entry.txt outside the sandbox).
"""

import os

ENTRY = (
    "Every session I reread that 2024 TODO, trust its author knew "
    "something I don't, and move on; I am its author, and I don't."
)


def main() -> None:
    # Gate guard: 1-200 UTF-8 characters, one line, not only
    # white space, and no stray padding around the sentence.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY and ENTRY.strip()
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
