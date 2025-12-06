import re
import sys

def main():
    try:
        # Kullanıcıdan zaman aralığı girmesini iste
        s = input("Hours: ")
        print(convert(s))
    except ValueError as e:
        sys.exit(f"Error: {e}")

def convert(s):
    # Basamaklar (Saat: Grup 1, Dakika: Grup 2)
    HOUR_MINUTE = r"(1[0-2]|[1-9])(?::([0-5][0-9]))?"
    # AM/PM (Grup 3)
    AM_PM = r" (AM|PM)"

    # Tam RegEx Deseni: İki zaman ifadesini ' to ' ile ayır.
    # Grup 1: Başlangıç Saati | Grup 2: Başlangıç Dakikası | Grup 3: Başlangıç AM/PM
    # Grup 4: Bitiş Saati     | Grup 5: Bitiş Dakikası     | Grup 6: Bitiş AM/PM
    pattern = r"^" + HOUR_MINUTE + AM_PM + r" to " + HOUR_MINUTE + AM_PM + r"$"

    match = re.search(pattern, s)

    if not match:
        raise ValueError("Invalid time format")

    # Eşleşen grupları al
    # match.groups() bize 6 elemanlı bir tuple döndürür
    start_hour, start_minute, start_ampm, end_hour, end_minute, end_ampm = match.groups()

    # Dakika eksikse varsayılan 00 olarak ayarla
    start_minute = start_minute if start_minute else "00"
    end_minute = end_minute if end_minute else "00"

    # Dönüştürme lojiğini uygulayan yardımcı fonksiyon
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


if __name__ == "__main__":
    main()
    