def test_addition():
    assert add(10, 5) == 15


def test_subtraction():
    assert subtract(10, 5) == 5

def test_multiplication():
    assert multiply(5, 4) == 20


def test_division():
    assert divide(20, 4) == 5


def test_division_by_zero():
    try:
        divide(10, 0)
        assert False
    except ValueError:
        assert True

def test_percentage():
    assert percentage(200, 15) == 30

def test_power():
    assert power(2, 3) == 8

def test_square_root():
    assert sqrt_value(9) == 3


def test_negative_square_root():
    try:
        sqrt_value(-9)
        assert False
    except ValueError:
        assert True
