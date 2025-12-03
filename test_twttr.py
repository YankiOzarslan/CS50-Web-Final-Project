def main():
    # Kullanıcıdan metin girişi al
    text = input("Input: ")

    # shorten fonksiyonunu çağırarak sesli harfleri kaldır
    short_text = shorten(text)

    # Sonucu ekrana yazdır
    print(f"Output: {short_text}")

def shorten(word):
    # Sesli harfleri içeren bir liste tanımla
    vowels = ['a', 'e', 'i', 'o', 'u']

    # Yeni, sesli harflerin çıkarıldığı metni tutacak boş bir dize
    new_word = ""

    # Metindeki her karakteri tek tek kontrol et
    for char in word:
        # Karakterin küçük harf hali (örneğin 'A' -> 'a') sesli harfler listesinde DEĞİLSE
        if char.lower() not in vowels:
            # Karakteri yeni dizeye ekle
            new_word += char

    # Sesli harfleri çıkarılmış dizeyi döndür
    return new_word

# Programın çalışması main fonksiyonu ile başlar
if __name__ == "__main__":
    main()
