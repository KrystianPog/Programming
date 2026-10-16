# lista 5 zadanie 1

from tkinter import *
from tkinter import ttk
import requests
import json

# Geting information from a site
try:
    url = 'http://api.nbp.pl/api/exchangerates/tables/A/'
    request_ob = requests.get(url)
    result = request_ob.json()
    PLN = {"currency": "złoty", "code": "PLN", "mid": 1}
    result[0]['rates'].append(PLN)
    json_string = json.dumps(result, indent=4)
    json_file = open('Lista 5/waluty.json', 'w')
    json_file.write(json_string)
    json_file.close
except requests.ConnectionError:
    print('Używanie poprzedniego pliku z kursami walut z powodu braku połączenia z internetem')

# Geting currency names
json_file = open('Lista 5/waluty.json', 'r')
data = json.load(json_file)

names=[]
for name in data[0]['rates']:
    names.append(name['code'])

json_file.close

# main options
root = Tk()
root.geometry('475x150')
root.resizable(False, False)
root.title('Przelicznik walut')
root.configure(background='#faf2e4')
options = {'padx': 5, 'pady': 5}

label = Label(root, text='\t', background='#faf2e4')
label.grid(column=0, rowspan=3)

# first combobox
label = Label(root, text='Waluta poczatkowa:', background='#faf2e4')
label.grid(row=0, column=1, sticky=W)
selected_currency_1 = StringVar()
currency_cb = ttk.Combobox(root, textvariable=selected_currency_1)
currency_cb['values'] = names
currency_cb['state'] = 'readonly'

currency_cb.grid(row=1, column=1, sticky=W, **options)

# arrow
label = Label(root, text='---->', background='#faf2e4')
label.grid(row=1, column=2, **options)

# second combobox
label = Label(root, text='Waluta wyjściowa:', background='#faf2e4')
label.grid(row=0, column=3, sticky=W)
selected_currency_2 = StringVar()
currency_cb = ttk.Combobox(root, textvariable=selected_currency_2)
currency_cb['values'] = names
currency_cb['state'] = 'readonly'

currency_cb.grid(row=1,column=3, **options)

# currency entry
e1 = Entry(root)
e1.grid(row=2, column=1, **options)

# convert button
def callback(currency_input, currency_output):
    from_currency = currency_input.get()
    to_currency = currency_output.get()
    amount = e1.get()
    if from_currency != '' and to_currency != '' and amount.isdigit():
        a = names.index(from_currency)
        b = names.index(to_currency)
        amount = float(amount)
        
        json_file = open('Lista 5/waluty.json', 'r')
        data = json.load(json_file)

        ex_rate_1 = data[0]['rates'][a]['mid']
        ex_rate_2 = data[0]['rates'][b]['mid']

        final_amount = round(amount * (ex_rate_1/ex_rate_2), 2)
        label = Label(root, text=str(final_amount), background='#faf2e4')
        label.grid(row=2, column=3, **options)

CONVERT = Button(root, text='Convert', command=lambda: callback(selected_currency_1, selected_currency_2))
CONVERT.grid(row=2, column=2, **options)

# quit button
QUIT = Button(root, text='Quit', command=quit, background='red')
QUIT.grid(row=4, column=3, sticky=SE, **options)


root.mainloop()