import string
from password_generator import generate_password

def test_generate_password_length():
    password = generate_password()
    assert len(password) == 20

def test_generate_password_has_15_uppercase():
    password = generate_password()
    uppercase_count = sum(1 for c in password if c in string.ascii_uppercase)
    assert uppercase_count == 15

def test_generate_password_has_5_special_characters():
    password = generate_password()
    special_count = sum(1 for c in password if c in string.punctuation)
    assert special_count == 5

def test_generate_password_no_lowercase_no_digits():
    password = generate_password()
    assert all(c not in string.ascii_lowercase for c in password)
    assert all(c not in string.digits for c in password)

def test_generate_password_is_random():
    p1 = generate_password()
    p2 = generate_password()
    assert p1 != p2