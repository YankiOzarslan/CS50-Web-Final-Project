from twttr import shorten

# Büyük ve küçük harfli seslileri kaldırır
def test_vowels_case_insensitivity():
    assert shorten("Twitter") == "Twttr"
    assert shorten("AEIOUaeiou") == ""

# Sayıları korur
def test_numbers_preserved():
    assert shorten("CS50") == "CS50"
    assert shorten("12345") == "12345"

# Noktalama ve boşlukları korur
def test_punctuation_and_spaces():
    assert shorten("What is CS50?") == "Wht s CS50?"

# Tüm test fonksiyonlarınızın başında mutlaka 'test_' olmasına dikkat edin.
