from pathlib import Path

CALL_HEADLINE = "BTC closes tomorrow near $47,500, up about 1.5%"
CALL_RATIONALE = "the CPI selloff overshot, $46k bids held twice, and thin weekend books let shorts cover toward $48k."
ENTRY = ": ".join((CALL_HEADLINE, CALL_RATIONALE))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
