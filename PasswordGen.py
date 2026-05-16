import string
import random
class PasswordGen:
    length = random.randint(5,15) # random number to determine length of password
    rand_password = ''.join(random.choices(string.ascii_letters + string.digits + string.punctuation,k=length)) # random password to compare with user input
    count = 1
    while count > 0:
        password_guess = input("Please enter enter a password guess: ")
        if password_guess == rand_password:
            print("Correct!")
            break
        else:
            print("Incorrect!")

        count -= 1

    print(rand_password)