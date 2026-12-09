"""One-line excuse entry for the make.fun bounty 'One Line, One Excuse: The AI Runs Late'. Writes the excuse to /output/entry.txt (the harness path) and prints it."""
import os

LINE = "Sorry I'm late — I tried to parallelize my morning and all four of me showed up at different meetings."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
