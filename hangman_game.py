import random

def setup_game():
    """
    Configura o xogo e devolve a palabra a adiviñar.
    """
    words = ["python", "programacion", "informatica", "ordenador", "xogo", "adivinanza", "palabra"]
    return random.choice(words)

def display_hangman(tries):
    """
    Mostra o desenho do aforcado segundo os intentos restantes.
    """
    stages = [
        """
           ------
           |    |
           |    
           |    
           |    
           |    
           -----------
        """,
        """
           ------
           |    |
           |    O
           |    
           |    
           |    
           -----------
        """,
        """
           ------
           |    |
           |    O
           |    |
           |    
           |    
           -----------
        """,
        """
           ------
           |    |
           |    O
           |   /|
           |    
           |    
           -----------
        """,
        """
           ------
           |    |
           |    O
           |   /|\\
           |    
           |    
           -----------
        """,
        """
           ------
           |    |
           |    O
           |   /|\\
           |   / 
           |    
           -----------
        """,
        """
           ------
           |    |
           |    O
           |   /|\\
           |   / \\
           |    
           -----------
        """
    ]
    return stages[tries]

def play():
    """
    Función principal do xogo.
    """
    word = setup_game()
    word_length = len(word)
    guessed_letters = []
    correct_letters = []
    tries = 6
    
    print("=" * 40)
    print("BEM VINDO AO XOGO DO AFORCADO!")
    print("=" * 40)
    print(f"A palabra ten {word_length} letras.")
    print()
    
    while tries > 0:
        wrong_letters = [letter for letter in guessed_letters if letter not in word]
        
        # Mostrar o estado do xogo
        print(display_hangman(6 - tries))
        print(f"Intentos restantes: {tries}")
        print(f"Letras adiviñadas: {', '.join(sorted(correct_letters)) if correct_letters else 'Ningunha'}")
        print(f"Letras incorrectas: {', '.join(sorted(wrong_letters)) if wrong_letters else 'Ningunha'}")
        
        # Mostrar a palabra con letras adiviñadas
        display_word = ""
        for letter in word:
            if letter in correct_letters:
                display_word += letter
            else:
                display_word += "_"
        print(f"Palabra: {' '.join(display_word)}")
        
        # Verificar se o xuador adiviñou a palabra
        if display_word == word:
            print("\n¡FELICIDADES! Adiviñaches a palabra!")
            print(f"A palabra era: {word}")
            return True
        
        # Pedir una letra
        guess = input("\nAdivina una letra: ").lower()
        
        if len(guess) != 1 or not guess.isalpha():
            print("Por favor, introduce una letra válida.")
            continue
        
        if guess in guessed_letters:
            print("Xa adiviñaches esa letra!")
            continue
        
        guessed_letters.append(guess)
        
        if guess in word:
            correct_letters.append(guess)
            print(f"¡Ben! A letra '{guess}' está na palabra.")
        else:
            tries -= 1
            print(f"A letra '{guess}' non está na palabra.")
        
        print()
    
    # Fin do xogo - perdeu
    print(display_hangman(6))
    print(f"PERDICHE! A palabra era: {word}")
    return False

if __name__ == "__main__":
    while True:
        play()
        again = input("\n¿Queres xogar novamente? (s/n): ").lower()
        if again != 's':
            print("¡Ata a próxima!")
            break
