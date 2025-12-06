import re

def convert(s):
    # Saat (1-12) ve İsteğe Bağlı Dakika (00-59)
    # Grup 1: Saat | Grup 2: Dakika
    HOUR_MINUTE = r"(1[0-2]|[1-9])(?::([0-5][0-9]))?"

    # AM veya PM (Grup 3)
    AM_PM = r" (AM|PM)"

    # Tam RegEx Deseni: ^TIME1 to TIME2$
    pattern = r"^" + HOUR_MINUTE + AM_PM + r" to " + HOUR_MINUTE + AM_PM + r"$"

    match = re.search(pattern, s)

    if not match:
        raise ValueError("Invalid time format")

    # Grupları al: Başlangıç ve Bitiş zamanları için 3'er adet (toplam 6)
    start_hour, start_minute, start_ampm, end_hour, end_minute, end_ampm = match.groups()

    # Dakika eksikse 00 olarak ayarla
    start_minute = start_minute if start_minute else "00"
    end_minute = end_minute if end_minute else "00"

    # Dönüştürme lojiği
    def to_24_hour(hour, ampm):
        h = int(hour)
        if ampm == "PM" and h != 12:
            h += 12
        elif ampm == "AM" and h == 12:
            h = 0
        return f"{h:02}"

    # Dönüşümü uygula
    start_24h = to_24_hour(start_hour, start_ampm)
    end_24h = to_24_hour(end_hour, end_ampm)

    return f"{start_24h}:{start_minute} to {end_24h}:{end_minute}"
