def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # 1. Kural: Uzunluk (2-6 karakter arası)
    if not (2 <= len(s) <= 6):
        return False

    # 2. Kural: İlk iki karakter harf olmalı
    # Python'da [0:2] dilimi ilk iki karakteri verir. isalpha() sadece harf mi diye kontrol eder.
    if not s[0:2].isalpha():
        return False

    # Kural 3, 4 ve 5'i (Sayıların Konumu ve İlk Sayının Sıfır Olmaması) tek bir döngüde kontrol et
    # İki durum takip edilmeli: Sayıların başladığı yer ve ilk sayının sıfır olup olmadığı.

    # Sayıların başladığı indeksi tutar. Başlangıçta None (Henüz sayı görmedik)
    first_digit_index = None

    for i in range(len(s)):
        char = s[i]

        # Kural 6: Geçerli karakterler (Harf veya Sayı)
        if not char.isalnum():
            # Noktalama işareti veya özel karakter içeriyorsa geçersiz
            return False

        if char.isdigit():
            # Sayı görüldüğünde
            if first_digit_index is None:
                # Eğer ilk kez sayı görüyorsak, bu indeksi kaydet
                first_digit_index = i

                # Kural 5: İlk sayı '0' olamaz
                if char == '0':
                    return False

            # Sayı görmeye devam ediyoruz, sorun yok.

        elif char.isalpha():
            # Harf görüldüğünde
            if first_digit_index is not None:
                # Kural 4: Sayıdan sonra harf gelirse (plakanın ortasında sayı var) geçersiz
                return False

    # Tüm döngüyü hatasız geçtiyse, plaka geçerlidir.
    # Kural 3: Sayılar sadece sonda kullanılabilir kuralı, Kural 4 ile zaten kontrol edilmiş oldu.

    return True


if __name__ == "__main__":
    main()
