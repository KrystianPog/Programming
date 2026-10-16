# lista 3 zad 2

def change_new_line(path: str, system: str):
    "Funkcja zamieniająca znaki końca linii z unixowych na windowosowe w dwie strony"
    text = open(path, "r").read()
    if system == "windows":
        output = open(path, "w", newline = "\n")
    if system == "unix":
        output = open(path, "w", newline = "\r\n")
   
    output.write(text)

change_new_line("Lista 3/example inputs/folder1/dokument1.txt", "windows" )