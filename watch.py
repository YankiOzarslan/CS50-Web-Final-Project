import re
import sys

def main():
    # Örnek HTML dizesi
    html_input = input("HTML: ")
    print(parse(html_input))

def parse(s):
    # Regex deseni:
    # 1. ^<iframe  -> <iframe> etiketiyle başla
    # 2. .*src="   -> src= niteliğine kadar herhangi bir karakteri eşleştir
    # 3. https?://  -> http:// veya https:// protokolünü eşleştir
    # 4. (?:www\.)? -> www. kısmını isteğe bağlı eşleştir (yakalama grubu değil)
    # 5. youtube\.com/embed/ -> youtube.com/embed/ yolunu eşleştir
    # 6. ([^"]+)   -> Tırnak işaretine kadar olan her şeyi yakala (Burası Video ID'dir - Grup 1)
    # 7. ".*>$     -> src niteliğini kapatan tırnak ve iframe etiketini kapatan > işaretini eşleştir

    pattern = r'^<iframe.*src="https?://(?:www\.)?youtube\.com/embed/([^"]+)".*>$'

    # Dizenin başlangıcından sonuna kadar eşleşme ara (re.search)
    match = re.search(pattern, s, re.IGNORECASE)

    if match:
        # Eşleşme bulunduysa, Grup 1'i (video ID'si) al
        video_id = match.group(1)

        # Yeni kısa URL formatını döndür
        return f"https://youtu.be/{video_id}"
    else:
        # Eşleşme bulunamazsa None döndür
        return None

if __name__ == "__main__":
    main()
