import random

animals = {
    "lion": "I am the king of the jungle",
    "elephant": "I am the largest land animal",
    "dog": "I am a loyal pet animal",
    "cat": "I like milk and say meow",
    "cow": "I give milk"
}

animal = random.choice(list(animals.keys()))
hint = animals[animal]

print("🐾 Welcome to Animal Guessing Game 🐾")
print("Hint:", hint)

guess = input("Guess the animal: ").lower()

if guess == animal:
    print("🎉 Correct! You guessed the right animal.")
else:
    print("❌ Wrong guess!")
    print("The correct animal was:", animal)
