import random

n = random.randint(1, 10)
guess = int(input("Enter any number !"))

while n != guess:
    if guess < n:
        print("Too low")
        guess = int(input("Enter any number !"))
    elif guess > n:
        print("Too high")
        guess = int(input("Enter any number !"))
    else:
        break
print(f"The random number is {n}")
