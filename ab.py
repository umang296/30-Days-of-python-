secret_number = 10
num_of_tries = 1
guess_limit = 3

while num_of_tries < guess_limit:
    guess = int(input("Guess a number: "))
    num_of_tries += 1

    if secret_number == guess:
        print("You got it correct")
        break

else:
    print(f"Sorry you failed !")