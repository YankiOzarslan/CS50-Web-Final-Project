
import random  


def main():
    while True:
        try:
            level = int(input("Level: "))


            while level < 1:
                level = int(input("Level: "))

            random_number = random.randint(1, level)
            guessed_number = int(input("Guess: "))


            while guessed_number < 1:
                guessed_number = int(input("Guess: "))


            if guessed_number < random_number:
                print("Too small!")
                continue


            elif guessed_number > random_number:
                print("Too large!")
                continue


            else:
                print("Just right!")
                exit()


        except ValueError:
            continue


main()
