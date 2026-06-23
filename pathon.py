import random

def play_hangman():
    
    words_list = ["python", "coding", "codealpha", "github", "script"]
    
    
    secret_word = random.choice(words_list)
    

    guessed_letters = set()
    

    incorrect_guesses_left = 6
    
    print("Welcome to CodeAlpha Hangman Game!")
    print("---------------------------------")
    print(f"The word has {len(secret_word)} letters.")
    
    
    while incorrect_guesses_left > 0:
        print("\nWord: ", end="")
        
       
        displayed_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                displayed_word += letter + " "
            else:
                displayed_word += "_ "
        print(displayed_word.strip())
        
        
        if "_" not in displayed_word:
            print("\n🎉 Congratulations! You guessed the word correctly! 🎉")
            break
            
        print(f"Remaining incorrect guesses allowed: {incorrect_guesses_left}")
        print(f"Letters guessed so far: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
        
       
        guess = input("Guess a letter: ").lower().strip()
        
       
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Invalid input! Please enter a single alphabet letter.")
            continue
            
        if guess in guessed_letters:
            print(f"⚠️ You have already guessed the letter '{guess}'. Try a different one.")
            continue
            
     
        guessed_letters.add(guess)
        
        
        if guess in secret_word:
            print(f"✅ Good job! '{guess}' is in the word.")
        else:
            print(f"❌ Oops! '{guess}' is not in the word.")
            incorrect_guesses_left -= 1
            
   
    if incorrect_guesses_left == 0:
        print("\n💀 Game Over! You ran out of guesses.")
        print(f"The correct word was: '{secret_word}'")


if __name__ == "__main__":
    play_hangman()  