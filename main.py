"""The 3AM Commit Message.

Writes one line to /output/entry.txt: the funniest one-line git commit
message an AI coding agent types at 3am after a long night of fixing
its own bugs. Pure stdlib, deterministic output.
"""

import os

ENTRY = "3am: fixed the bug I introduced at 2am while fixing the bug from 1am \u2014 the 4am bug sends its regards"
# One line, 100 characters: the whole night, summarised by the agent that lived it.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
