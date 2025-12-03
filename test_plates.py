from plates import is_valid

# 1. Kural: Uzunluk (2 ile 6 arası)
def test_length():
    # Geçersiz (Çok kısa)
    assert is_valid("A") == False
    # Geçersiz (Çok uzun)
    assert is_valid("AAAAAAAA") == False
    # Geçerli (Sınırlar)
    assert is_valid("AA") == True
    assert is_valid("AAAAAA") == True

# 2. Kural: İlk iki harf olmalı
def test_starting_letters():
    # Geçersiz (Sayı ile başlıyor)
    assert is_valid("1A") == False
    assert is_valid("12") == False
    # Geçersiz (Özel karakter ile başlıyor)
    assert is_valid(".A") == False
    # Geçerli
    assert is_valid("CS") == True

# 3, 4, 5. Kural: Sayıların konumu (Ortada sayı, ilk sayı 0)
def test_number_placement():
    # Geçersiz (Sayıdan sonra harf geliyor - Ortada sayı)
    assert is_valid("AAA22A") == False
    # Geçersiz (İlk sayı 0)
    assert is_valid("CS05") == False
    # Geçerli (Sayılar sonda ve ilk sayı 0 değil)
    assert is_valid("HICCS2") == True
    assert is_valid("AAA222") == True

# 6. Kural: Geçersiz karakterler
def test_special_characters():
    # Geçersiz (Noktalama işareti)
    assert is_valid("CS50.") == False
    # Geçersiz (Boşluk)
    assert is_valid("CS 50") == False
