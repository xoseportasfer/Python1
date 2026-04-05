import random
import string

def generate_password():
    """
    Generate a random password with exactly 15 uppercase letters and 5 special characters.
    Total length: 20 characters. No lowercase letters or digits.
    """
    uppercase = ''.join(random.choice(string.ascii_uppercase) for _ in range(15))
    special = ''.join(random.choice(string.punctuation) for _ in range(5))
    password = uppercase + special
    # Shuffle to randomize order
    password_list = list(password)
    random.shuffle(password_list)
    return ''.join(password_list)

if __name__ == "__main__":
    password = generate_password()
    print(f"Contrasinal xerada: {password}")