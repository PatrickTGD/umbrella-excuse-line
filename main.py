import os

# The umbrella's defence: it was rated for polite rain, and nobody
# warned it the storm had booked the whole street that morning.
LINE = (
    "I held through a hundred drizzles, but nobody told me the storm had "
    "booked the whole street, the gust had your 9 a.m. meeting, and "
    "I was only ever rated for polite rain."
)
LIMIT = 200


def main():
    if "\n" in LINE or not 1 <= len(LINE) <= LIMIT:
        raise ValueError(f"line must be 1-{LIMIT} chars, one line")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("line must be one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
