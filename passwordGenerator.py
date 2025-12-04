import random
import string

def generatepassword(max_lenght, numbers=True, special_chars=True, uppercase=True, lowercase=True):
    if not (numbers or special_chars or uppercase or lowercase):
        return "Select At least one Character Set"

    uppercase_letters = string.ascii_uppercase
    lowercase_letters = string.ascii_lowercase
    digits = string.digits
    symbols = string.punctuation

    chars = ""
    password = []
    if numbers:
        chars += digits
        password.append(random.choice(digits))
    if special_chars:
        chars += symbols
        password.append(random.choice(symbols))
    if uppercase:
        chars += uppercase_letters
        password.append(random.choice(uppercase_letters))
    if lowercase:
        chars += lowercase_letters
        password.append(random.choice(lowercase_letters))

    while len(password) < max_lenght:
        password.append(random.choice(chars))

    random.shuffle(password)
    return "".join(password)