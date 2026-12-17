"""The table that the program prints."""

from tabulate import tabulate


def as_table(amounts: dict[str, float]) -> str:
    return tabulate(
        sorted(amounts.items()), headers=["currency", "amount"], floatfmt=".2f"
    )
