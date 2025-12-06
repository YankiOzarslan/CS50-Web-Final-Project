import re
import sys

def main():
    # Kullanıcıdan bir IP adresi girmesini iste
    ip_input = input("IPv4 Address: ")
    if validate(ip_input):
        print("True")
    else:
        print("False")

def validate(ip):
    # Basamak (Octet) için regex deseni
    octet_pattern = r"(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[0-9]{1,2})"

    # Tam IPv4 deseni: ^(basamak)\.(basamak)\.(basamak)\.(basamak)$
    ipv4_pattern = r"^" + octet_pattern + r"\." + octet_pattern + r"\." + octet_pattern + r"\." + octet_pattern + r"$"

    if re.search(ipv4_pattern, ip):
        return True
    else:
        return False

if __name__ == "__main__":
    main()
