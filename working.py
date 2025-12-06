import re
import sys

# Ana dönüştürme mantığını içeren fonksiyon
def convert(s):
    # 1. Regex Deseni Tanımlama

    # HOUR_MINUTE: Saat (1-12) ve İsteğe bağlı Dakika (00-59)
    # Grup 1: Saat (1[0-2]|[1-9])
    # Grup 2: Dakika ([0-5][0-9]) veya None
    HOUR_MINUTE = r"(1[0-2]|[1-9])(?::([0-5][0-9]))?"

    # AM_PM: AM veya PM (Grup 3)
    AM_PM = r" (AM|PM)"

    # Tam RegEx Deseni: ^BaşlangıçZamanı to BitişZamanı$
    # Regex, dizeyi baştan sona (^) ve ($) tam olarak eşleştirmeyi zorlar.
    # Bu, '9 AM - 5 PM' gibi geçersiz ayırıcıları veya '9AM' gibi boşluksuz formatları engeller.
    pattern = r"^" + HOUR_MINUTE + AM_PM + r" to " + HOUR_MINUTE + AM_PM + r"$"

    match = re.search(pattern, s)

    if not match:
        # Eğer desen eşleşmezse (geçersiz format, ayırıcı, vb.), ValueError fırlat
        raise ValueError("Invalid time format")

    # Eşleşen grupları al (toplam 6 grup: 3 başlangıç, 3 bitiş)
    start_hour, start_minute, start_ampm, end_hour, end_minute, end_ampm = match.groups()

    # Dakika eksikse varsayılan 00 olarak ayarla
    start_minute = start_minute if start_minute else "00"
    end_minute = end_minute if end_minute else "00"

    # 2. 12 Saatlikten 24 Saatliğe Dönüştürme Lojik
    def to_24_hour(hour, ampm):
        h = int(hour)

        if ampm == "PM" and h != 12:
            h += 12  # PM: 1-11 arasıysa 12 ekle (örn: 5 PM -> 17)
        elif ampm == "AM" and h == 12:
            h = 0    # AM: 12 AM ise 00 yap (örn: 12 AM -> 00)

        # Saati 2 basamaklı dize formatına döndür (örn: 5 -> 05)
        return f"{h:02}"

    # Başlangıç ve Bitiş saatlerini dönüştür
    start_24h = to_24_hour(start_hour, start_ampm)
    end_24h = to_24_hour(end_hour, end_ampm)

    # Nihai 24 saatlik formatı döndür
    return f"{start_24h}:{start_minute} to {end_24h}:{end_minute}"


def main():
    # CS50 testlerinin beklediği davranış için, sadece convert fonksiyonunu çağırıyoruz.
    # Böylece convert() içeride hata fırlattığında, bu hata yakalanmadan
    # programın sonlanmasına neden olur, bu da testlerin beklediği ValueError çıktısını verir.

    try:
        s = input("Hours: ")
        print(convert(s))
    except EOFError:
        pass # Eğer test ortamı veya kullanıcı CTRL+D ile çıkarsa
    except ValueError as e:
        # Eğer kullanıcıdan girdi alınırken hata olursa diye bunu tutabiliriz
        # Ancak, check50 genellikle sadece convert(s) içindeki hatayı bekler.
        # Bu durumda 'pass' veya 'sys.exit(str(e))' kullanmak daha güvenlidir
        sys.exit(e)


if __name__ == "__main__":
    main()
