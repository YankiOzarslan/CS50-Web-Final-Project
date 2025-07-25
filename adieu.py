import inflect

p = inflect.engine()
listNames = []

while True:
    try:
        name = input("Name: ")
        listNames.append(name)
    except EOFError:
        break

print()
formatted_names = p.join(listNames)
print(f"Adieu, adieu, to {formatted_names}")
