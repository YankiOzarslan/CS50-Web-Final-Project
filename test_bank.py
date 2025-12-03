# bank.py dosyasındaki value fonksiyonunu import ediyoruz
from bank import value

# 1. Kural: "Hello" ile başlayanlar (0 $)
def test_zero_fee():
    # Tam "Hello"
    assert value("Hello") == 0
    # Boşluklu "Hello"
    assert value(" Hello ") == 0
    # Küçük harf
    assert value("hello") == 0
    # Cümle içinde
    assert value("Hello, World!") == 0

# 2. Kural: 'H' ile başlayanlar ama "Hello" olmayanlar (20 $)
def test_twenty_fee():
    # Sadece 'H' ile başlayanlar
    assert value("Hi") == 20
    assert value("Howdy") == 20
    # Küçük harf ve boşluk
    assert value(" how are you ") == 20

# 3. Kural: Diğer her şey (100 $)
def test_hundred_fee():
    # Başka harfle başlayanlar
    assert value("Good Morning") == 100
    # Rakamla başlayanlar
    assert value("123") == 100
    # Boşlukla başlayan ama 'h' içermeyenler
    assert value(" what's up ") == 100
