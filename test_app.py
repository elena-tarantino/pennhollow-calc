import app


def test_add():
    assert app.add(2, 3) == 5


def test_subtract():
    assert app.subtract(5, 3) == 2


def test_multiply():
    assert app.multiply(4, 3) == 12


def test_percent_of():
    assert app.percent_of(25, 200) == 12.5
