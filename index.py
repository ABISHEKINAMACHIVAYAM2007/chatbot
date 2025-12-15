import random

# List of predefined words
words = ["python", "hangman", "coding", "program", "computer"]

# Choose a random word
word = random.choice(words)
guessed_letters = []
attempts = 6

print("Welcome to Hangman!")
print("Guess the word, one letter at a time.")

while attempts > 0:
    display_word = ""
    
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    
    print("\nWord:", display_word.strip())
    print("Remaining attempts:", attempts)
    
    # Check if word is fully guessed
    if "_" not in display_word:
        print("You guessed the word! You win.")
        break
    
    guess = input("Enter a letter: ").lower()
    
    if guess in guessed_letters:
        print("You already guessed that letter.")
    elif guess in word:
        print("Correct guess.")
        guessed_letters.append(guess)
    else:
        print("Wrong guess.")
        guessed_letters.append(guess)
        attempts -= 1

if attempts == 0:
    print("\nGame over. The word was:", word)
