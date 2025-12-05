import sys
import os
from PIL import Image, ImageOps

def main():
    # 1. Argüman Kontrolü
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_path = sys.argv[1]
    output_path = sys.argv[2]

    # 2. Uzantı Kontrolü
    # Dosya uzantılarını alma ve küçük harfe çevirme
    input_ext = os.path.splitext(input_path)[1].lower()
    output_ext = os.path.splitext(output_path)[1].lower()

    valid_exts = [".jpg", ".jpeg", ".png"]

    if input_ext not in valid_exts or output_ext not in valid_exts:
        sys.exit("Invalid input or output extension")

    # Uzantıların uyumlu olup olmadığını kontrol et
    if input_ext != output_ext:
        sys.exit("Input and output have different extensions")

    # 3. Görüntü İşleme
    try:
        process_image(input_path, output_path)
    except FileNotFoundError:
        sys.exit(f"Input file not found: {input_path}")
    except Exception as e:
        # Pillow'dan kaynaklanabilecek diğer hataları yakalamak için
        sys.exit(f"An error occurred during image processing: {e}")


def process_image(input_file, output_file):
    # Gömlek görüntüsünü yükle
    shirt = Image.open("shirt.png")

    # Kullanıcı görüntüsünü yükle
    photo = Image.open(input_file)

    # Gömlek görüntüsünün boyutlarını al
    shirt_size = shirt.size

    # Kullanıcı fotoğrafını gömlek boyutuna uydurmak için kırp (crop)
    # ImageOps.fit, fotoğrafı kırparak ve ortalayarak istenen boyuta getirir
    # method=Image.Resampling.BICUBIC, kırpma sırasında daha iyi kalite sağlar
    photo_fit = ImageOps.fit(photo, shirt_size, method=Image.Resampling.BICUBIC)

    # Gömlek görüntüsünü fotoğrafın üzerine yapıştır
    # Gömlek görüntüsünün saydamlığını korumak için maske olarak kendisini kullan
    photo_fit.paste(shirt, shirt, mask=shirt)

    # Sonucu yeni dosyaya kaydet
    photo_fit.save(output_file)


if __name__ == "__main__":
    main()
