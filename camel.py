def main():
    camel=input("camelCase: ")
    print("snakeCase: ", end="")
    for char in camel :
        if char.isupper():
            print("_"+char.lower(),end="")
        else:
            print(char, end="")
    print()

main()
