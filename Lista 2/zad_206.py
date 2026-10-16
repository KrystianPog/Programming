# lista 2 zad 6

def generate_calculations(expression: str):
    """Funkcja generująca reprezentacje graficzną mnożenia/dodawania/odejmowania dwóch liczb w formie słupka"""
    expression = expression.strip()
    if(expression.count("+") + expression.count("-") + expression.count("*") == 1):
        for character in expression:
            if(character.isdigit() != 1):
                operator = character
                if(character != "+" and character != "-" and character != "*"):
                    return print("To nie jest równanie które policzę")
                    
        result = str(eval(expression))
        elements = expression.split(operator)
        elements.append(result)

        length = 0
        for numbers in elements:
            length = max(length, len(numbers))

        print(elements[0].rjust(length + 1))
        print(operator + elements[1].rjust(length))
        print("-" * (length + 1))
        print(result.rjust(length + 1))

    else:
        print("To nie jest równanie które policzę")

print("Dodawanie:")
generate_calculations("9971+32 ")
print("\n" + "Mnożenie:")
generate_calculations(" 9971*32")
print("\n" + "Odejmowanie:")
generate_calculations(" 9971-320  ")
print("\n" + "Inne znaki niż liczby:")
generate_calculations("12+4%")
print("\n" + "Więcej niz jeden operator:")
generate_calculations("152+-54")