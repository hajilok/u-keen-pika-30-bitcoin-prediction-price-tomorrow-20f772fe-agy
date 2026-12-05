"""Deterministic BTC price forecast entrypoint for make.fun program/v1."""

from pathlib import Path
import sys

FORECAST = (
    "BTC Dec 6, 2026 UTC close: $44,100. "
    "Spot ($44,750) ranges $43,000-$45,200 after -$1.25B Thu-Fri ETF exits. "
    "Pricing Monday's reopen and Dec 9 FOMC (93% hike) fades $650 to the midpoint; "
    "a $3.2B long flush curbs selling. "
    "Room ±$650; wrong above $45,200 on a squeeze."
)


def main() -> None:
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    text = FORECAST.strip()
    encoded = text.encode("utf-8")
    assert "\n" not in text and "\r" not in text, "Forecast must be single-line"
    assert 1 <= len(text) <= 280, f"Character count out of bounds: {len(text)}"
    assert 1 <= len(encoded) <= 280, f"Byte count out of bounds: {len(encoded)}"
    (out_dir / "entry.txt").write_bytes(encoded)


if __name__ == "__main__":
    main()
