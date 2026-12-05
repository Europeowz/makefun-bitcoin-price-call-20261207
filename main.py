"""Bitcoin Closing Price on 7 December.

Writes one exact Bitcoin price call plus one sentence of reasoning to
/output/entry.txt: 1 to 240 characters.

Deterministic: the call is a fixed constant -- no randomness, no clock,
no environment input -- so every run writes byte-identical output.

Price basis (CoinGecko, 2026-12-05 ~20:50 UTC): BTC $43,185, down 10.7%
in 24h; daily closes $59,632 (Dec 2) -> $58,890 (Dec 3) -> $52,885
(Dec 4) -> $43,185 (Dec 5), a $16,400 three-day flush that broke the
$50,000 level. The call holds just above the $42,000 shelf: the flush
exhausts forced sellers and the weekend close drifts sideways.
"""

from pathlib import Path

CALL = "Bitcoin closes 7 December at $42,618, holding just above the $42,000 shelf after a $16,400 three-day flush exhausts forced sellers and the weekend close drifts sideways."


def validate_call(text: str) -> None:
    """Self-check against the competition gate: /output/entry.txt must be
    UTF-8 text of 1 to 240 characters, not only white space, and the call
    must hold exactly one exact price plus one sentence of reasoning."""
    if not (1 <= len(text) <= 240) or not text.strip():
        raise ValueError(f"call fails the gate: {len(text)} characters")
    if "\n" in text or "\r" in text:
        raise ValueError("call must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("call must be exactly one sentence")
    if "$42,618" not in text:
        raise ValueError("call must state the exact price to the dollar")


def main() -> None:
    validate_call(CALL)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(CALL, encoding="utf-8")


if __name__ == "__main__":
    main()
