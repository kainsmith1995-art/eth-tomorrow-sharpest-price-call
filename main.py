from pathlib import Path


ENTRY = "ETH will rise as renewed U.S. spot-ETH ETF net inflows drive demand; a sustained print below $3,250 proves this bullish call wrong."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
