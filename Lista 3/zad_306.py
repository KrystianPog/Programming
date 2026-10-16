# lista 3 zad 6

from bs4 import BeautifulSoup
import requests
import webbrowser

def article_finder():
    """Funkcja wyświetlająca tytuły artykułów z wikipedii i otwierająca ten który spodobał się użytkownikowi"""
    while True:
        link = "https://en.wikipedia.org/wiki/Special:Random"
        page = requests.get(link)
        soup = BeautifulSoup(page.content, "html.parser")
        title = soup.find(class_ = "firstHeading").text
        user_input = input(f'Open "{title}"? <y/n> ')
        
        if user_input == "y":
            webbrowser.open(f'https://en.wikipedia.org/wiki/{title}')
            break
        elif user_input == "n":
            continue
        else:
            break

article_finder()