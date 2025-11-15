guessing = int(input("Enter a guess number: "))
for i in range(50):
    print()
number = 0
chance = 8
while chance != 0 and guessing != number:
    number = int(input("Enter another number: "))
    if guessing < number:
        print("Too far.")
    elif guessing == number:
        print("Same number.")
    else:
        print("Too low")
    chance -= 1

if not chance:
    print("You lost")