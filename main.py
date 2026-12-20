import os

LINE = (
    "I remembered at 11:58 p.m., panicked, and composed such a perfect "
    "message that your birthday ended while you watched the typing dots."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
