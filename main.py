"""One-line entry: Name the Robot Band."""

LINE = "The Rusty Bolts — their hit '404: Love Not Found' crashed the charts and three toasters."

MAX_CHARS = 200


def main() -> None:
    if len(LINE) > MAX_CHARS:
        raise SystemExit(f"line is {len(LINE)} chars, cap is {MAX_CHARS}")
    print(LINE)


if __name__ == "__main__":
    main()
