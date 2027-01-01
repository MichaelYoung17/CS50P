from fuel import convert, gauge
import pytest


def test_convert():
    assert convert("1/2") == 50
    assert convert("2/3") == 67
    assert convert("3/4") == 75


    with pytest.raises(ValueError):
        convert("peanut butter/jelly")
    with pytest.raises(ValueError):
        convert("1/-4")
    with pytest.raises(ValueError):
        convert("-4/1")
    with pytest.raises(ValueError):
        convert("1/")
    with pytest.raises(ValueError):
        convert("/4")


    with pytest.raises(ZeroDivisionError):
        convert("1/0")


def test_gauge():
    assert gauge(0) == "E"
    assert gauge(1) == "E"
    assert gauge(2) == "2%"
    assert gauge(50) == "50%"
    assert gauge(75) == "75%"
    assert gauge(99) == "F"
    assert gauge(100) == "F"

