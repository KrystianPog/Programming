# lista 6 zadanie 1

from tkinter import *
from tkinter import Button as Button_
from pylab import *

root = Tk()

# main options
root.geometry('715x670')
root.resizable(False, False)
root.title('WolframBetha')
root.configure(background='#faf2e4')
root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=4)
root.columnconfigure(2, weight=1)
root.columnconfigure(3, weight=4)
options = {'padx': 5, 'pady': 5}
label = Label(root, text='\t', background='#faf2e4')
label.grid(row=3, column=4, sticky=E)

# entry for a equation of a function
label = Label(root, text='f(x) = ', background='#faf2e4')
label.grid(row=1, column=0, sticky=E)
Func = StringVar()
e1 = Entry(root, textvariable=Func)
e1.grid(row=1, column=1, sticky=EW, **options)

# X and Y ranges
label = Label(root, text='X range =', background='#faf2e4')
label.grid(row=2, column=0, sticky=E)
XR = StringVar()
e2 = Entry(root, textvariable=XR)
e2.grid(row=2, column=1, sticky=EW, **options)

label = Label(root, text='Y  range =', background='#faf2e4')
label.grid(row=2, column=2, sticky=E)
YR = StringVar()
e3 = Entry(root, textvariable=YR)
e3.grid(row=2, column=3, sticky=EW, **options)

# X and Y lables and title
label = Label(root, text='Graph title =', background='#faf2e4')
label.grid(row=1, column=2, sticky=E)
Title =StringVar()
e4 = Entry(root, textvariable=Title)
e4.grid(row=1, column=3, sticky=EW, **options)

label = Label(root, text='X label =', background='#faf2e4')
label.grid(row=3, column=0, sticky=E)
XN = StringVar()
e5 = Entry(root, textvariable=XN)
e5.grid(row=3, column=1, sticky=EW, **options)
label = Label(root, text='Y label =', background='#faf2e4')
label.grid(row=3, column=2, sticky=E)
YN = StringVar()
e6 = Entry(root, textvariable=YN)
e6.grid(row=3, column=3, sticky=EW, **options)

# create a canvas 
canvas=Canvas(root, width=650, height=480, background="white")
canvas.grid(row=0, columnspan=6, **options)
template = PhotoImage(file="Lista 6/template.png")
canvas.create_image(0,0, anchor="nw", image=template)

# legend checkbox
Check = IntVar()
LEGEND = Checkbutton(root,text='legend', variable=Check, onvalue=1, offvalue=0, background='#faf2e4')
LEGEND.grid(row=3, column=5, sticky=W, **options)

# draw button
def draw():
    """Funkcja licząca wykresy i wstawiająca je w canvas"""
    functions = Func.get().split(",")
    xrange = XR.get().split(",")
    yrange = YR.get().split(",")
    name = Title.get()
    xname = XN.get()
    yname = YN.get()
    clf()
    for func in functions:
        x = linspace(int(xrange[0]),int(xrange[1]))
        y = [eval(func) for x in linspace(int(xrange[0]),int(xrange[1]))]
        plot(x,y, label=func)
    
    if Check.get()==1:
        legend()

    xlim(int(xrange[0]),int(xrange[1]))
    ylim(int(yrange[0]),int(yrange[1]))
    xlabel(xname)
    ylabel(yname)
    title(name)

    savefig("Lista 6/function.png")
    global img
    img = PhotoImage(file="Lista 6/function.png")
    canvas.create_image(0,0, anchor="nw", image=img)

DRAW = Button_(root, text='Draw', command=lambda: draw())
DRAW.grid(row=4, column=2, **options)

# quit button
QUIT = Button_(root, text='Quit', command=quit, background='red')
QUIT.grid(row=5, column=5, **options)


root.mainloop()