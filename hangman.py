import random

def play_hangman():
    # Word list and hangman visual stages
    words = ["python", "programming", "hangman", "developer", "computer", "algorithm"]
    stages = [
        """
           --------

           |      |
           |      O

           |     \\|/
           |      |
           |     / \\
           -
        """,
        """
           --------

           |      |
           |      O

           |     \\|/
           |      |
           |     / 
           -
        """,
        """
           --------

           |      |
           |      O

           |     \\|/
           |      |
           |      
           -
        """,
        """
           --------

           |      |
           |      O

           |     \\|
           |      |
           |      
           -
        """,
        """
           --------

           |      |
           |      O

           |      |
           |      |
           |      
           -
        """,
        """
           --------

           |      |
           |      O

           |    
           |      
           |     
           -
        """,
        """
           --------

           |      |
           |      

           |    
           |      
           |     
           -
        """
    ]

    word = random.choice(words).lower()
    guessed_letters = []
    tries = 6
    guessed_word = ["_"] * len(word)

    print("Welcome to Hangman!")

    while tries > 0 and "_" in guessed_word:
        print(stages[tries])
        print(f"Word: {' '.join(guessed_word)}")
        print(f"Guessed letters: {', '.join(guessed_letters)}")
        
        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue
        
        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try again.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print(f"Good job! '{guess}' is in the word.")
            for i, letter in enumerate(word):
                if letter == guess:
                    guessed_word[i] = guess
        else:
            print(f"Sorry, '{guess}' is not in the word.")
            tries -= 1

    if "_" not in guessed_word:
        print(f"Congratulations! You guessed the word: {word}")
    else:
        print(stages[0])
        print(f"Game over! The word was: {word}")

if __name__ == "__main__":
    play_hangman()
