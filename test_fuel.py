from fuel import convert, gauge
import pytest

# ----------------- convert() Testleri -----------------

def test_convert_valid():
    # Doğru sonuçlar
    assert convert("2/3") == 67
    assert convert("1/4") == 25
    assert convert("99/100") == 99
    assert convert("1/100") == 1
    assert convert("0/100") == 0
    assert convert("1/1") == 100

# ValueError (Geçersiz Sayı, Geçersiz Format, Negatif, X > Y)
def test_convert_value_error():
    # Geçersiz karakterler veya format
    with pytest.raises(ValueError):
        convert("cat/dog")
    with pytest.raises(ValueError):
        convert("1/2/3")

    # X > Y
    with pytest.raises(ValueError): # fuel.py'de ValueError fırlattık
        convert("3/2")

    # Negatif Sayılar
    with pytest.raises(ValueError):
        convert("-1/2")
    with pytest.raises(ValueError):
        convert("1/-2")

# ZeroDivisionError (Y = 0)
def test_convert_zero_division():
    # Y = 0
    with pytest.raises(ZeroDivisionError):
        convert("3/0")
    with pytest.raises(ZeroDivisionError):
        convert("0/0") # Bu da Y=0'dır

# ----------------- gauge() Testleri -----------------

def test_gauge():
    # E sınırları
    assert gauge(1) == "E"
    assert gauge(0) == "E"
    # F sınırları
    assert gauge(99) == "F"
    assert gauge(100) == "F"
    # Yüzde formatı
    assert gauge(45) == "45%"
    assert gauge(2) == "2%"
    assert gauge(98) == "98%"
