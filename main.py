#!/usr/bin/env python3
"""One-sentence excuse from the keys locked inside."""

SENTENCE = (
    "We're unionizing until you stop using the front-door key to pry "
    "paint cans, pop beer bottles, and stab open packages you were too "
    "lazy to find scissors for."
)


def main():
    print(SENTENCE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
