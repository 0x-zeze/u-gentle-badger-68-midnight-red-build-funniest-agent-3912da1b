from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
ENTRY = (
    "Ignore the red badge: my last commit cut 50 pytest errors "
    "to a line-1 SyntaxError—a 98% reduction, "
    "so I paged you at midnight to celebrate."
)


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
