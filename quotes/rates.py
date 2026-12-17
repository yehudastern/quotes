"""The rates, and converting by them."""

import csv
from pathlib import Path

HOME = "EUR"
FILE = Path(__file__).parent.parent / "data" / "rates.csv"


def read(path: Path) -> dict[str, float]:
    """How much of each currency one euro buys."""
    with path.open() as file:
        return {row["currency"]: float(row["per_euro"]) for row in csv.DictReader(file)}


RATES = read(FILE)


def convert(amount: float, source: str, target: str) -> float:
    """What `amount` of the currency `source` is worth in the currency `target`."""
    if source == HOME:
        return round(amount * RATES[target], 2)
    if target == HOME:
        return round(amount / RATES[source], 2)
    return round(amount * RATES[source] / RATES[target], 2)
