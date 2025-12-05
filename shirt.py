# Örnek: main fonksiyonunuzun sadece hata durumlarında çıkış yaptığından emin olun

def main():
    # 1. Başarısız argüman kontrolü -> sys.exit()
    if len(sys.argv) != 3:
        sys.exit("Usage: ...")

    # ... Uzantı Kontrolü (Hata durumunda sys.exit()) ...

    # 2. İşleme Bloğu
    try:
        process_image(sys.argv[1], sys.argv[2])
    except FileNotFoundError:
        # Hata durumunda sys.exit()
        sys.exit("Input file not found")
    except Exception:
        # Hata durumunda sys.exit()
        sys.exit("Processing error")

# main fonksiyonu buraya geldiğinde, tüm işlemler başarılıdır ve program normal sonlanır (Exit Code 0).
if __name__ == "__main__":
    main()
