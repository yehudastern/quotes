# quotes

Converts an amount of money from one currency to others, by the rates in `data/rates.csv`: how much of
each currency one euro buys.

```
$ python3 -m quotes 100 USD
currency      amount
----------  --------
EUR            80.00
GBP            68.00
ILS           320.00
```

`python3 -m quotes 100 USD --save` also writes the table to a file, `quotes-USD.csv`.

## Work on it

```
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt -r requirements-dev.txt
.venv/bin/pytest
```

The pipeline, `.github/workflows/checks.yml`, checks every push: the lint, the tests, and the program itself.
