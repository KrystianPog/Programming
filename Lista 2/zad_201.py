# lista 2 zad 1

from random import randint

def generate_password(length: int = 8):
    """Funkcja generująca hasło domyślnie o długości 8"""
    password = ""
    for _ in range(length):
        password += chr(randint(33,126))
    return password

print(generate_password())
print(generate_password(25))