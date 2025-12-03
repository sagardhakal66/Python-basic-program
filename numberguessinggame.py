import random

def choose_difficulty():
    print("Select Level of difficulty you want to play:")
    print("1. Easy (10 attempts)")
    print("2. Medium (8 attempts)")
    print("3. Hard (5 attempts)")
    
    while True:
        choice = input("Enter your difficulty level (1-3): ").strip()
        
        if choice == "1":
            return 10
        elif choice == '2':
            return 8
        elif choice == '3':
            return 5
        else:
            print("Your choice is invalid, please try again")

def number_guessing_game():
    print("Welcome to number guessing game by Sagar Dhakal!")
    
    attempts = choose_difficulty()
    secret_number = random.randint(1, 100)
    print(f"\nNumber selected between 1 to 100")
    print(f"You have {attempts} attempts.\n")
    
    for attempt in range(1, attempts + 1):
        try:
            guess = int(input(f"Attempt {attempt}/{attempts} - Enter your guess: "))
        except ValueError:
            print("Please enter a valid number")
            continue
            
        if guess == secret_number:
            print(f"Correct! You have guessed the number in {attempt} attempt(s).") 
            return
        elif guess > secret_number:
            print("Too high! Try again.\n")
        else:
            print("Too low! Try again.\n")
    
    print(f"The game is over and the correct number was {secret_number}")
def play_again() :
    while True:
        choice= input("/n Would you like to play again(y/n):").strip().lower()
        if choice in ['y','yes']:
            return True
        elif choice in['n','no']:
            return False
        else:
            print("Please enter 'y' for yes and 'n' for no")



if __name__ == "__main__":
    while True:
        number_guessing_game()
        if not play_again():
         print ("Thanks for Playing Goodbye!!!!!!!!!!")
         break
   