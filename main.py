# Santa's backup reindeer, introduced in one line.
import os

LINE = "Meet Blitzen's understudy: Kevin. He has one antler, a parking ticket, and absolutely no fear of rooftops."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
