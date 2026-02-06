# Guessing game 
secret_number = 10
num_of_tries = 1
guess_limit = 3

while num_of_tries < guess_limit:
    guess = int(input("Guess a number: "))
    num_of_tries += 1

    if guess == secret_number:
        print("You won!")
        break 
    

else:
    print("You have failed!")