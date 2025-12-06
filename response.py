import validators
import sys

def main():
    # 1. Kullanıcıdan girdiyi al
    try:
        email_input = input("What's your email address? ")
    except EOFError:
        # Test ortamında (check50) Ctrl+D (EOF) hatasını yönetmek için
        sys.exit()

    # 2. Doğrulama işlemini yap
    validate_email(email_input)


def validate_email(email):
    # validators.email() fonksiyonunu kullanarak doğrulamayı gerçekleştir
    # Eğer adres geçerliyse, fonksiyon True döndürür.
    # Eğer adres geçersizse, fonksiyon bir ValidationError nesnesi döndürür,
    # bu da Python'da False olarak kabul edilir.

    # Adresi küçük harfe çevirmek (isteğe bağlı ama önerilir)
    email = email.strip().lower()

    if validators.email(email):
        print("Valid")
    else:
        print("Invalid")


if __name__ == "__main__":
    main()
