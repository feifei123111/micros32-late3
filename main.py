import os

LINE = (
    "Sorry — the train doors closed on my bag and I had to choose "
    "between being late and arriving as half a commuter."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
