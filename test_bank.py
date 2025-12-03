def main():
    # Kullanıcıdan selamlamayı al
    greeting = input("Greeting: ")

    # Hesaplanan cezayı (fee) yazdır
    print(f"${value(greeting)}")


def value(greeting):
    # Selamlama metnini temizle: baştaki ve sondaki boşlukları kaldır ve tüm harfleri küçült
    cleaned_greeting = greeting.strip().lower()

    # Kural 1: "hello" ile başlıyorsa 0 $
    if cleaned_greeting.startswith("hello"):
        return 0

    # Kural 2: 'h' ile başlıyorsa ancak "hello" ile başlamıyorsa 20 $
    # (startswith("hello") zaten kontrol edildiği için, sadece 'h' ile başlayıp başlamadığına bakmak yeterli)
    elif cleaned_greeting.startswith("h"):
        return 20

    # Kural 3: Diğer tüm durumlar 100 $
    else:
        return 100


if __name__ == "__main__":
    main()
