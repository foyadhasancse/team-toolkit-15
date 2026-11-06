def test_square_root():
    assert sqrt_value(9) == 3


def test_negative_square_root():
    try:
        sqrt_value(-9)
        assert False
    except ValueError:
        assert True