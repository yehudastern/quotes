"""Converts money between currencies, and prints the results as a table."""

from quotes.table import as_table
from quotes.rates import RATES, convert

__all__ = ["RATES", "as_table", "convert"]
