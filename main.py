import os

LINE = "DON'T TELL YOUR BROTHER, BUT YOU'RE MY FAVORITE. why does it say he's typing?"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
