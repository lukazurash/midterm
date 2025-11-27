#  sityvebs davamato axsnebi
import random 
words = [
    "book", "tree", "fish", "cake", "star", "bird", "door", "milk", "lamp", "snow",
    "orange", "banana", "guitar", "pencil", "window", "jungle", "planet", "castle", "pirate", "animal",
    "elephant", "mountain", "computer", "umbrella", "adventure", "chocolate", "dinosaur", "pineapple", "notebook", "volcano"
]
def hungman():
    rand_word = random.choice(words)
    print(f'Guess the word it contains {len(rand_word)} letters')
    guessed = ['_'] * len(rand_word)
    print(' '.join(guessed))
    print()
    wrong_letter = []
    lives = 7

    while lives > 0 and '_' in guessed:
        guess = input("Enter a single letter or guess the whole word: ").lower()

        if not guess.isalpha():
            print("Please enter a letter (a-z).")
            continue
        if len(guess) > 1:
            if guess == rand_word:
                print(f"Congratulations! You guessed the word: {rand_word}")
                break
            else:
                lives -= 1
                print(f"Wrong word! You have {lives} lives left.")
                continue
        if guess in wrong_letter or guess in guessed:
            print(f"You already chose the letter '{guess}', please choose another one.")
            continue
        index_list = []
        for ind, let in enumerate(rand_word):
            if guess == let:
                index_list.append(ind)
        if index_list:
            for i in index_list:
                guessed[i] = guess
            print("Good guess!")
        else:
            wrong_letter.append(guess)
            lives -= 1
            print(f"Wrong letter! You have {lives} lives left.")
        print(' '.join(guessed))
        if wrong_letter:
            print("Wrong letters:", ', '.join(wrong_letter))
        print()
    if '_' not in guessed:
        print(f"Congratulations! You guessed the word: {rand_word}")
    else:
        print(f"Game over! The word was: {rand_word}")


hungman()