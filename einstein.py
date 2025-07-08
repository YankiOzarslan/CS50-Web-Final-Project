def main():
    mass = int(input("mass: "))
    energy = convert(mass)
    print(energy)

def convert(mass):
    c = 300000000
    return mass * c ** 2

main()
