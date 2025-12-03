def main():
    # Kullanıcıdan geçerli bir kesir formatında girdi alana kadar döngü
    while True:
        try:
            # Kullanıcıdan yakıt oranını kesir formatında al
            fuel_input = input("Fraction: ")

            # Kesiri yüzdeye çevir
            percentage = convert(fuel_input)

            # Yüzdeyi E, F veya % formatında çıktıya dönüştür
            result = gauge(percentage)

            # Sonucu yazdır ve döngüden çık
            print(result)
            break

        # Hata yakalama blokları
        except (ValueError, ZeroDivisionError, AssertionError):
            # Geçersiz format (ValueError), Y=0 (ZeroDivisionError) veya X>Y (AssertionError)
            # durumlarında döngü tekrar çalışır.
            pass


def convert(fraction):
    """
    X/Y formatındaki kesiri alır, yüzdeye çevirir ve hata kontrolü yapar.
    """
    try:
        # Kesiri '/' işaretinden bölerek X (Pay) ve Y (Payda) stringlerini al
        X_str, Y_str = fraction.split("/")
    except ValueError:
        # '/' içermeyen veya yanlış formatta olan girdiler için ValueError fırlat
        raise ValueError

    try:
        # X ve Y'yi tam sayıya çevir
        X = int(X_str)
        Y = int(Y_str)
    except ValueError:
        # X veya Y tam sayıya çevrilemiyorsa (örneğin 'a/b') ValueError fırlat
        raise ValueError

    # Hata Kontrolü 1: Y 0 olamaz
    if Y == 0:
        raise ZeroDivisionError

    # Hata Kontrolü 2: X, Y'den büyük olamaz (X <= Y olmalı)
    if X > Y:
        # X > Y durumunda bir AssertionError fırlatılır (CS50'nin test beklentisine uyum için)
        raise AssertionError

    # Hata Kontrolü 3: X veya Y negatif olamaz (Bu genellikle ValueError ile de yakalanabilir,
    # ancak kesinlik için X < 0 kontrol edilebilir, Y < 0 zaten int() hatasına düşebilir)
    if X < 0 or Y < 0:
        raise ValueError

    # Yüzdeyi hesapla ve en yakın tam sayıya yuvarla
    percentage = round((X / Y) * 100)

    return percentage


def gauge(percentage):
    """
    Hesaplanan yüzdeye göre E, F veya yüzdelik değeri döndürür.
    """

    # Kural 1: E (Empty / Boş)
    if percentage <= 1:
        return "E"

    # Kural 2: F (Full / Dolu)
    elif percentage >= 99:
        return "F"

    # Kural 3: Yüzdelik değer
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()
