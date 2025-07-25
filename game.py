import random

# 1 ile 100 arasında rastgele bir sayı seç
answer = random.randint(1, 100)

while True:
    try:
        guess = int(input("Guess: "))
        if guess < answer:
            print("Too small!")
        elif guess > answer:
            print("Too large!")
        else:
            print("Just right!")
            break
    except ValueError:
        pass
