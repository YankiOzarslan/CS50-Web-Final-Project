
import sys

def main():
    # 1. Argüman Kontrolü
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    elif not sys.argv[1].endswith(".py"):
        sys.exit("Not a Python file")

    # 2. Dosya Okuma ve Sayma
    try:
        count = count_lines(sys.argv[1])
        # 3. Sonucu Yazdırma
        print(count)

    except FileNotFoundError:
        sys.exit("File does not exist")


def count_lines(file_path):
    count = 0
    with open(file_path, "r") as file:
        for line in file:
            # Satırın başındaki ve sonundaki tüm boşlukları temizle
            clean_line = line.strip()

            # Eğer satır boş değilse (uzunluk > 0) VE yorum satırı değilse (# ile başlamıyorsa)
            if clean_line and not clean_line.startswith("#"):
                count += 1
    return count

if __name__ == "__main__":
    main()
