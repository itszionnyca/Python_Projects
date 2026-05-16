import time
import random
class CountdownTimer:
    while True:
        user_input = int(input("Please enter 1 for user input timer or 2 for computer generated timer: "))
        if user_input == 1 or user_input == 2:
            break
        else:
            print(f"{user_input} is not a valid option, please try again.")

    def userCountdown(timer):
        while timer > 0:
            print(f"Time remaining: {timer}s")
            time.sleep(1)
            timer -= 1
        print("Time's up!")

    def computerCountdown(random_time):
        while random_time > 0:
            print(f"Time remaining: {random_time}s")
            time.sleep(1)
            random_time -= 1
        print("Time's up!")

    if user_input == 2:
        computerCountdown(random_time = random.randint(1,120))
    if user_input == 1:
        timer = int(input("Please enter a number to count down from: "))
        userCountdown(timer)