import random
number = random.randint(1,100)
guesses = 0
while (guesses < 5):
    answer = int(input("Enter a number: "))
    if(answer == number):
        guesses = 6
    else:
        if answer < number:
            print("Number is higher")
        else:
            print("Number is lower")
        guesses = guesses + 1
if guesses == 6:
    print("You win")
else:
    print("You lose")
