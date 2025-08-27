import random

def guessnumber():
    guesses = 0
    randomnumber = random.randint(1, 500)
    guess = None

    
    while guess != randomnumber:
        try:
            guess = int(input("Whats your guess: "))
            guesses += 1
            

            if guess < randomnumber:
                print("To low try again")
            elif guess > randomnumber:
                print("To high try again")
            elif guess == randomnumber:
                print(f"You did it! you got it in {guesses} attempts")
        except ValueError:
            print("ENTER A NUMBER FOOL")          


guessnumber()






