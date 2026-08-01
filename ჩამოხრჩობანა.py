
import random

MAX_ATTEMPTS = 6

HANGMAN_STAGES = [
    """
       ------
       |    |
       |
       |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    --------
    """,
]


def load_words():


    path = "words.txt"
    with open(path, "r", encoding="utf-8") as f:
        words = [line.strip() for line in f if line.strip()]
    # words = []
    # for line in f:
    #     clean_line = line.strip()
    #     if clean_line:
    #         words.append(clean_line)
    if not words:
        raise ValueError("სიტყვების ფაილი ცარიელია.")
    return words


def choose_word(words):

    return random.choice(words)


def display_word(word, guessed_letters):

    return " ".join(letter if letter in guessed_letters else "_" for letter in word)


# result = ""
# for letter in word:
#     if letter in guessed_letters:
#         result += letter + " "
#     else:
#         result += "_ "



def play_round(word):

    guessed_letters = set()
    wrong_letters = set()
    attempts_left = MAX_ATTEMPTS

    while attempts_left > 0:
        print(HANGMAN_STAGES[MAX_ATTEMPTS - attempts_left])
        print("სიტყვა: " + display_word(word, guessed_letters))
        print(f"დარჩენილი მცდელობები: {attempts_left}")
        if wrong_letters:
            print("არასწორი ასოები: " + ", ".join(sorted(wrong_letters)))

        guess = input("გამოიცანით ასო (ან მთელი სიტყვა): ").strip().lower()

        if not guess:
            print("გთხოვთ, შეიყვანოთ ასო ან სიტყვა.\n")
            continue

        # მთელი სიტყვის გამოცნობა
        if len(guess) > 1:
            if guess == word:
                guessed_letters.update(word)
                print(HANGMAN_STAGES[MAX_ATTEMPTS - attempts_left])
                print("სიტყვა: " + display_word(word, guessed_letters))
                print(f"\nგილოცავთ! სწორად გამოიცანით სიტყვა: {word}\n")
                return True
            else:
                attempts_left -= 1
                print("არასწორია.\n")
                continue

        letter = guess

        if not guess.isalpha():
            print("გთხოვთ შეიყვანოთ მხოლოდ ასოები.\n")
            continue

        if letter in guessed_letters or letter in wrong_letters:
            print("ეს ასო უკვე სცადეთ.\n")
            continue

        if letter in word:
            guessed_letters.add(letter)
            print("სწორია!\n")
        else:
            wrong_letters.add(letter)
            attempts_left -= 1
            print("არასწორია.\n")

        if all(ch in guessed_letters for ch in word):
            print(HANGMAN_STAGES[MAX_ATTEMPTS - attempts_left])
            print("სიტყვა: " + display_word(word, guessed_letters))
            print(f"\nგილოცავთ! სწორად გამოიცანით სიტყვა: {word}\n")
            return True

    print(HANGMAN_STAGES[MAX_ATTEMPTS])
    print(f"თამაში დამთავრდა. სიტყვა იყო: {word}\n")
    return False


def main():
    print("=" * 40)
    print("კეთილი იყოს თქვენი მობრძანება Hangman-ში!")
    print("=" * 40 + "\n")

    words = load_words()

    while True:
        word = choose_word(words)
        play_round(word)

        again = input("გსურთ თამაშის გაგრძელება? (დიახ/არა): ").strip().lower()
        if again not in ("დიახ", "კი", "y", "yes"):
            print("\nნახვამდის!")
            break
        print()


if __name__ == "__main__":
    main()