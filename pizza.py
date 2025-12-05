import sys
import csv
# CSV içeriğini düzgün bir tabloya dönüştürmek için kullanılan kütüphane
from tabulate import tabulate

def main():
    # 1. Argüman Kontrolü
    # Dosya adı dahil olmak üzere tam olarak 2 argüman beklenir
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    input_file = sys.argv[1]

    # 2. Dosya Uzantısı Kontrolü
    if not input_file.endswith(".csv"):
        sys.exit("Not a CSV file")

    # 3. Dosya Okuma ve Hata Yönetimi
    try:
        # CSV dosyasını okur ve tablo olarak yazdırır
        print(read_and_tabulate_csv(input_file))

    except FileNotFoundError:
        sys.exit("File does not exist")

def read_and_tabulate_csv(file_path):
    table = []

    with open(file_path, "r") as file:
        reader = csv.reader(file)

        # CSV dosyasındaki tüm satırları bir listeye (table) ekle
        for row in reader:
            table.append(row)

    # tabulate fonksiyonu ile listeyi düzgün bir ASCII tablosuna dönüştür
    # headers="firstrow": İlk satırı başlık olarak kullan
    # tablefmt="grid": Tablonun formatını belirler (grid, simple, plain, vb.)
    return tabulate(table, headers="firstrow", tablefmt="grid")

if __name__ == "__main__":
    main()
