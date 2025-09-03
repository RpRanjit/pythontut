import random

words = (
    "apple", "banana", "grape", "orange", "pineapple", "mango", "peach", "cherry", "strawberry", "blueberry",
    "raspberry", "watermelon", "kiwi", "papaya", "pear", "plum", "apricot", "nectarine", "lime", "lemon",
    "car", "truck", "motorcycle", "bicycle", "scooter", "airplane", "helicopter", "train", "bus", "boat",
    "dog", "cat", "lion", "tiger", "elephant", "giraffe", "monkey", "zebra", "bear", "fox",
    "happy", "sad", "angry", "excited", "scared", "bored", "tired", "sleepy", "nervous", "calm",
    "run", "walk", "jump", "climb", "crawl", "swim", "fly", "drive", "ride", "throw",
    "book", "pen", "pencil", "notebook", "eraser", "marker", "ruler", "paper", "folder", "glue",
    "table", "chair", "desk", "lamp", "bed", "couch", "sofa", "shelf", "drawer", "closet",
    "school", "teacher", "student", "classroom", "homework", "exam", "lesson", "subject", "grade", "blackboard",
    "computer", "keyboard", "mouse", "monitor", "printer", "laptop", "tablet", "phone", "camera", "charger",
    "fire", "water", "earth", "air", "light", "dark", "cold", "hot", "wind", "rain"
)

hangman_art = {
    0: ("   ",
        "   ",
        "   "),
    1: (" o ",
        "   ",
        "   "),
    2: (" o ",
        " | ",
        "   "),
    3: (" o ",
        "/| ",
        "   "),
    4: (" o ",
        "/|\\",
        "   "),
    5: (" o ",
        "/|\\",
        "/  "),
    6: (" o ",
        "/|\\",
        "/ \\")
}


def display_man(wrong_guesses):
    print("*****************")
    for line in hangman_art[wrong_guesses]:
        print(line)


def display_hint(hint):
    print(" ".join(hint))


def display_answer(answer):
    print(" ".join(answer))


def main():
    answer = random.choice(words)
    # print("DEBUG:", answer)  # Uncomment for debugging
    hint = ["_"] * len(answer)
    wrong_guesses = 0
    guessed_letters = set()
    is_running = True

    while is_running:
        display_man(wrong_guesses)
        display_hint(hint)
        print(f"Guessed letters: {' '.join(sorted(guessed_letters))}")
        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.")
            continue

        guessed_letters.add(guess)

        if guess in answer:
            for i in range(len(answer)):
                if answer[i] == guess:
                    hint[i] = guess
        else:
            wrong_guesses += 1

        if "_" not in hint:
            display_man(wrong_guesses)
            display_hint(hint)
            print("🎉 You Win!")
            is_running = False
        elif wrong_guesses >= len(hangman_art) - 1:
            display_man(wrong_guesses)
            print("😢 You Lose! The correct word was:", answer)
            is_running = False


if __name__ == "__main__":
    main()
