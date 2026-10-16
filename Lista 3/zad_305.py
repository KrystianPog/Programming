# lista 3 zad 5

def check_parentheses(input: str):
    """Sprawdza poprawność nawiasów"""
    parantheses = "[{(<>)}]"
    new_string = ""
    for character in input:
        if character in parantheses:
            new_string += character

    while "[]" in new_string or "{}" in new_string or "()" in new_string or "<>" in new_string:
        new_string = new_string.replace("[]","")
        new_string = new_string.replace("{}","")
        new_string = new_string.replace("()","")
        new_string = new_string.replace("<>","")

    if new_string == "":
        return True
    else:
        return False

print(check_parentheses("(jkfkf[<5+8>=])(pp{l})"))