import random
class NumGuesser:
    random_number = random.randint(1,100)
    count = 10
    print(f"Hello this is a random number guesser. You have {count} guesses remaining.")
    while count > 0:
        user_input = int(input("Please enter a number: "))
        if random_number == user_input:
            print(f"You guessed correct!\n The number was {random_number}")
            break
        elif user_input < random_number:
            count = count - 1
            print(f"You guessed too low... {count} guesses remaining.")
        elif user_input > random_number:
            count = count - 1
            print(f"You guessed too high... {count} guesses remaining")
    if count == 0:
        print("You ran out of guesses.")
        print(f"The number was: {random_number}.")