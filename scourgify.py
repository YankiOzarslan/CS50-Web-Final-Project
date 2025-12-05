import sys
import csv

def main():
    # 1. Argüman Kontrolü
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    # 2. Uzantı Kontrolü
    if not input_file.endswith(".csv") or not output_file.endswith(".csv"):
        sys.exit("Both files must be CSV files")

    # 3. İşlemi Gerçekleştirme
    try:
        scourgify(input_file, output_file)
    except FileNotFoundError:
        sys.exit(f"Could not read {input_file}")


def scourgify(input_file, output_file):
    students = []

    # Giriş CSV dosyasını okuma (input_file)
    with open(input_file, "r") as infile:
        # csv.DictReader kullanarak başlıkları (name, house) otomatik almak
        reader = csv.DictReader(infile)

        for row in reader:
            # 1. "name" sütunundaki değeri al ve virgül+boşluk ile ayır
            try:
                last_name, first_name = row["name"].split(", ")
            except ValueError:
                # Eğer format beklenmedik ise (örneğin virgül yoksa), bu satırı atla
                continue

            # 2. Yeni bir sözlük oluşturarak temizlenmiş verileri kaydet
            students.append({
                "first": first_name.strip(),
                "last": last_name.strip(),
                "house": row["house"].strip() # house sütununu olduğu gibi al
            })

    # Çıkış CSV dosyasına yazma (output_file)
    with open(output_file, "w", newline="") as outfile:
        # Yeni sütun başlıklarını belirle
        fieldnames = ["first", "last", "house"]

        # csv.DictWriter kullanarak sözlük listesini CSV formatında yaz
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)

        # Başlık satırını yazdır
        writer.writeheader()

        # Temizlenmiş öğrenci verilerini yazdır
        writer.writerows(students)


if __name__ == "__main__":
    main()
