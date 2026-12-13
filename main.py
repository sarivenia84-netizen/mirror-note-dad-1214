#!/usr/bin/env python3
"""Simple script that generates entry.txt"""

import os

os.makedirs("/output", exist_ok=True)

with open("/output/entry.txt", "w") as f:
    f.write("Hello from main.py!\n")
    f.write("This entry was generated on Monday, December 14, 2026.\n")

print("main.py executed successfully. /output/entry.txt created.")