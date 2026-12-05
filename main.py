LINE = "My alarm snoozed itself three times, then chirped 'Good morning!' as I missed my job interview."

import os


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
