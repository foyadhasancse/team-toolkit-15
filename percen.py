def percentage(value, percent):
    return value * percent / 100




def test_percentage():
    assert percentage(200, 15) == 30