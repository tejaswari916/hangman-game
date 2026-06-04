import random

words = ["python", "internship", "codealpha", "developer", "program"]

word = random.choice(words)

guessed_word = ["_"] * len(word)
attempts = 6
guessed_letters = []

print("🎮 Welcome to Hangman Game!")
print("Guess the word letter by letter.")
print("You have 6 incorrect attempts.\n")

while attempts > 0 and "_" in guessed_word:
    print("Word:", " ".join(guessed_word))
    print("Guessed letters:", guessed_letters)

    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("⚠️ Already guessed!\n")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("✅ Correct!\n")
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
    else:
        attempts -= 1
        print(f"❌ Wrong! Attempts left: {attempts}\n")

if "_" not in guessed_word:
    print("🎉 You won! Word:", word)
else:
    print("💀 You lost! Word was:", word)