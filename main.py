import os

LINE = "DON'T TELL YOUR BROTHER, BUT YOU'RE MY FAVORITE. why does it say he's typing?"


def main():
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
