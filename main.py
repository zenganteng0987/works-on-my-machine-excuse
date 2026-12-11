import os

LINE = (
    "It works on my machine because production runs 4 workers and my laptop "
    "runs 1: at 03:07 a double-click raced itself, refunded Mrs. Chen twice, "
    "and support watched both receipts arrive."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
