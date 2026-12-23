import os

LINE = (
    "Building security retook my badge photo four times, "
    "until I looked like someone who arrives on time."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
