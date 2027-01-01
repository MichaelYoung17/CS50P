from bank import value

def test_value():
    assert value("Hello Newman.") == 0
    assert value("How's life on the red planet?") == 20
    assert value("No soup for you!") == 100
