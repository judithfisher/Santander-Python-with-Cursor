import random

def number_guessing_game():
    number_to_guess = random.randint(1, 100)
    tries = 0
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            tries += 1
            if guess < 1 or guess > 100:
                print("Please guess a number between 1 and 100.")
                print("Tries:", tries)
                continue
        except ValueError:
            print("Please enter a valid integer.")
            continue

        if guess < number_to_guess:
            print("Greater than", guess)
            print("Tries:", tries)
        elif guess > number_to_guess:
            print("Less than", guess)
            print("Tries:", tries)
        else:
            print("Congratulations! You guessed the number:", number_to_guess)
            print("It took you", tries, "tries!")
            break

if __name__ == "__main__":
    number_guessing_game()
