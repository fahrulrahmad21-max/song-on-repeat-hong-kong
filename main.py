import os

LINE = "Hong Kong by The Weeknd and Faye Wong — I replay the moment their voices cross like two city lights, and my headphones suddenly feel like midnight traffic."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as handle:
    handle.write(LINE)
