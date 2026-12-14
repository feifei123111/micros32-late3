import os

# Polish pass: swapped in a sharper either/or for the trapped bag.
LINE = (
    "Sorry — the train doors shut on my bag, and it was be late "
    "or arrive as half a commuter."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
