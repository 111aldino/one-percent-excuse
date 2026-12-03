import os

LINE = "I spent my last 1% on a dramatic pause, and honestly, the silence was my best work."  # one-percent excuse

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
