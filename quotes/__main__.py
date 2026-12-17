"""python -m quotes <amount> <currency> [--save]"""

from pathlib import Path

import click

from quotes import RATES, as_table, convert


@click.command()
@click.argument("amount", type=float)
@click.argument("currency", type=click.Choice(sorted(RATES)))
@click.option("--save", is_flag=True, help="Also write the table to a file.")
def main(amount: float, currency: str, save: bool) -> None:
    amounts = {
        target: convert(amount, currency, target)
        for target in RATES
        if target != currency
    }
    click.echo(as_table(amounts))
    if save:
        lines = [f"{name},{value}" for name, value in sorted(amounts.items())]
        Path(f"quotes-{currency}.csv").write_text(
            "currency,amount\n" + "\n".join(lines) + "\n"
        )


main()
