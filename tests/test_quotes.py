from quotes import as_table, convert


def test_from_euros():
    assert convert(10, "EUR", "ILS") == 40


def test_to_euros():
    assert convert(100, "USD", "EUR") == 80


def test_from_dollars_to_shekels():
    assert convert(100, "USD", "ILS") == 320


def test_from_shekels_to_pounds():
    assert convert(40, "ILS", "GBP") == 8.5


def test_the_table_is_in_order_of_the_names():
    lines = as_table({"USD": 1.25, "GBP": 0.85}).splitlines()
    assert [line.split()[0] for line in lines[2:]] == ["GBP", "USD"]
