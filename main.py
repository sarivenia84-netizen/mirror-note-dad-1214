"""Module for entry line specification."""

import os

ENTRY_LINE = "The spare toilet paper is under the sink. I'm not watching you, I'm watching the roll. — Dad"

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")
    print(ENTRY_LINE)