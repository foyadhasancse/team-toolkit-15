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
