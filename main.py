"""Deterministic BTC price forecast entrypoint for make.fun program/v1."""

from pathlib import Path
import sys

FORECAST = (
    "BTC Dec 6, 2026 UTC close: $46,600. "
    "At $45,200 (-23% 48h, RSI 13, -0.04% funding, -$150 basis), "
    "Sat-Sun ETF closure halts -$716M Thu exits; "
    "short cover fills 50% (+$1,400) of $2,800 CME gap to $48k, "
    "capped by Dec 9 FOMC hike risk. "
    "Room ±$800; wrong below $44k on liquidations."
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
