from random import choice

print("""
                ============================
                ✨    WELCOME TO HANGMAN   ✨
                ============================
Welcome User!
""")
HANGMAN_PICS = [
    """
       +---+
       |    |
            |
            |
            |
            |
    =========
    """,
    """
       +---+
       |    |
       O   |
            |
            |
            |
    =========
    """,
    """
       +---+
       |    |
       O   |
       |    |
            |
            |
    =========
    """,
    """
       +---+
       |    |
       O   |
      /|    |
            |
            |
    =========
    """,
    """
       +---+
       |    |
       O   |
      /|\   |
            |
            |
    =========
    """,
    """
       +---+
       |    |
       O   |
      /|\  |
      /    |
           |
    =========
    """,
    """
       +---+
       |    |
       O   |
      /|\  |
      / \  |
            |
    =========
    """
]
#All words
words = [
    "APPLE", "HOUSE", "TABLE", "GRASS", "WATER", "SMILE", "CLOUD", "BREAD",
    "ORANGE", "BUTTON", "WINDOW", "GARDEN", "FRIEND", "CANDLE", "MONKEY", "SUGARY",
    "PLANT", "CHAIR", "SLEEP", "LIGHT", "MOUSE", "BRUSH", "SUGAR", "SHEET",
    "PIZZA", "JUICE", "BERRY", "LEMON", "BANJO", "MANGO", "BASIC", "CLEAN",
    "FLOOR", "SOUND", "SWEET", "BROWN", "GREEN", "WHITE", "BLACK", "YOUTH",
    "BRAIN", "HEART", "SMELL", "TOAST", "SHIRT", "PANTS", "CROWN", "SCOOP",
    "BEACH", "CATCH","PYTHON","PLATE", "SPOON", "GLASS", "CUPCAKE", "BREADS", "CANDY", "SHEET", "PAPER",
    "PENCIL", "MARKER", "ERASER", "STAPLE", "COFFEE", "MILKED", "BOTTLE", "NAPKIN",
    "MIRROR", "TOWEL", "BLANK", "COVER", "CLOTH", "SHOES", "SOCKS", "WATCH",
    "PHONE", "ALARM", "CLOCK", "RADIO", "MUSIC", "SOUND", "LIGHTS", "BULBS",
    "FAN", "CHAIR", "TABLET", "SCREEN", "MOUSE", "KEYPAD", "CABLE", "WIRES",
    "PLUGS", "BRUSH", "COMBS", "CREAM", "LOTION", "SOAPY", "WATER", "JUICY",
    "FRUIT", "GRAPE", "PEACH", "GUAVA", "BERRY", "LEMON", "MELON", "BANJO"
]

while True:

    incorrect_guesses = 0
    guessed_letters = []
    secret_word = choice(words)
    display_word = ['_ '] * len(secret_word)
    display_word[1] = secret_word[1]
    display_word[3] = secret_word[3]

    print(f"The word has {len(secret_word)} letters.")
    print(' '.join(display_word))
    
    while incorrect_guesses < 6 and '_ ' in display_word:
        user_guess = input("\nEnter a letter (or 'quit' to quit): ").strip().upper()

        if user_guess == 'QUIT':
            print("Good Bye!")
            break
        
        if not user_guess.isalpha() or len(user_guess) != 1:
            print("Please enter a single alphabet letter.")
            continue

        if user_guess in guessed_letters:
            print("You've already guessed that letter.")
            continue

        guessed_letters.append(user_guess)

            

        if user_guess in secret_word:
            for i in range(len(secret_word)):
                if secret_word[i] == user_guess:
                    display_word[i] = user_guess
            print("Correct guess!")
            print(HANGMAN_PICS[incorrect_guesses])
            print(' '.join(display_word))
            
        else:
            print("Incorrect guess :(")
            print(' '.join(display_word))
            incorrect_guesses += 1
            print(HANGMAN_PICS[incorrect_guesses]) if incorrect_guesses !=6 else None
    

    if '_ ' not in display_word:
        print(" You Won!")
    else:
        print(" GAME OVER! You lose.")
        print(f"The word was: {secret_word}")

    play_again = input("Do you want to play again? (yes/no): ").strip().lower()
    if play_again not in ['yes', 'y']:
        print("Thanks for playing!")
        break
