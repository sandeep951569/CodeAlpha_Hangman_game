import random

# Predefined list of words
words = ["apple", "banana", "orange", "grapes", "mango"]

# Pick a random word
word = random.choice(words)
guessed = ["_"] * len(word)   # underscores for hidden letters
attempts = 6                  # max incorrect guesses
used_letters = []             # track guessed letters

print("Welcome to Hangman!")
print("Guess the word, one letter at a time.")
print("You have 6 incorrect guesses allowed.\n")

# Game loop
while attempts > 0 and "_" in guessed:
    print("Word:", " ".join(guessed))
    print("Used letters:", " ".join(used_letters))
    print(f"Remaining attempts: {attempts}")
    
    guess = input("Enter a letter: ").lower()
    
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.\n")
        continue
    
    if guess in used_letters:
        print("You already guessed that letter.\n")
        continue
    
    used_letters.append(guess)
    
    if guess in word:
        print("Good guess!\n")
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
    else:
        print("Wrong guess!\n")
        attempts -= 1

# End of game
if "_" not in guessed:
    print("Congratulations! You guessed the word:", word)
else:
    print("Game over! The word was:", word)
