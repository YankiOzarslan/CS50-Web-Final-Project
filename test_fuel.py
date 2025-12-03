import pytest
from fuel import convert, gauge

# ----------------- Testler: convert(fraction) -----------------

# Geçerli kesirler
def test_convert_valid():
    # Tam yüzde değerleri
    assert convert("1/4") == 25
    assert convert("3/4") == 75
    # Yuvarlama gerektiren değerler (Örn: 1/3 ~ 33%)
    assert convert("1/3") == 33
    # 0 ve 100 sınırları
    assert convert("0/100") == 0
    assert convert("100/100") == 100

# ZeroDivisionError (Y=0)
def test_convert_zero_division():
    with pytest.raises(ZeroDivisionError):
        convert("1/0")

# ValueError (X veya Y tam sayı değil veya X/Y formatında değil)
def test_convert_value_error():
    # Tam sayı olmayan girdi
    with pytest.raises(ValueError):
        convert("3/4.5")
    # Yanlış format (iki sayı ayrılmamış)
    with pytest.raises(ValueError):
        convert("cat")

# X > Y durumu (AssertionError kullanıldıysa)
def test_convert_x_greater_than_y():
    # Eğer fuel.py'de X > Y için AssertionError fırlatılıyorsa
    with pytest.raises(AssertionError):
        convert("6/5")

# ----------------- Testler: gauge(percentage) -----------------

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
