def main():
    # Program, geçerli bir girdi alana kadar döngüye devam eder.
    while True:
        try:
            # Kullanıcıdan kesir formatında yakıt miktarını al
            fuel_input = input("Fraction: ")

            # Hesaplama fonksiyonunu çağır
            percentage = convert(fuel_input)

            # Çıktı fonksiyonunu çağır ve döngüden çık
            print(gauge(percentage))
            break

        # Geçersiz kesir formatı (örn: 1/2/3, sadece 10, vb.)
        except ValueError:
            pass
        # Y'nin 0 olduğu durumlar (ZeroDivisionError)
        except ZeroDivisionError:
            pass
        # X > Y olduğu durumlar (custom hata)
        except AssertionError:
            pass


def convert(fraction):
    """
    X/Y formatındaki kesiri alır, yüzdeye çevirir ve hata kontrolü yapar.
    """

    # Kesiri '/' işaretinden bölerek X ve Y'yi al
    X_str, Y_str = fraction.split("/")

    # X ve Y'yi tam sayıya çevir
    X = int(X_str)
    Y = int(Y_str)

    # Hata Kontrolü 1: Y 0 olamaz
    if Y == 0:
        raise ZeroDivisionError

    # Hata Kontrolü 2: X, Y'den büyük olamaz (X <= Y olmalı)
    if X > Y:
        # X > Y durumunda bir AssertionError fırlatırız (Custom hata yönetimi için)
        raise AssertionError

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
