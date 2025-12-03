import pytest
from fuel import convert, gauge

# ----------------- convert() Testleri -----------------

# Geçerli kesirler
def test_convert_valid():
    assert convert("1/4") == 25
    assert convert("3/4") == 75
    # Yuvarlama gerektiren değerler
    assert convert("1/3") == 33
    # 0 ve 100 sınırları
    assert convert("0/100") == 0
    assert convert("100/100") == 100

# ZeroDivisionError (Y=0)
def test_convert_zero_division():
    with pytest.raises(ZeroDivisionError):
        convert("1/0")

# ValueError (Tam sayı olmayan, yanlış format veya negatif)
def test_convert_value_error():
    # Tam sayı olmayan girdi
    with pytest.raises(ValueError):
        convert("3/4.5")
    # Yanlış format
    with pytest.raises(ValueError):
        convert("cat")
    # Negatif girdiler
    with pytest.raises(ValueError):
        convert("-1/4")
    with pytest.raises(ValueError):
        convert("1/-4")

# X > Y durumu (AssertionError, çünkü fuel.py'de bu hatayı fırlattık)
def test_convert_x_greater_than_y():
    with pytest.raises(AssertionError):
        convert("6/5")

# ----------------- gauge() Testleri -----------------

# E ve F sınırları
def test_gauge_ef_limits():
    # E (<= 1)
    assert gauge(0) == "E"
    assert gauge(1) == "E"
    # F (>= 99)
    assert gauge(99) == "F"
    assert gauge(100) == "F"

# Yüzdelik değerler
def test_gauge_percentages():
    assert gauge(25) == "25%"
    assert gauge(50) == "50%"
    assert gauge(98) == "98%"
