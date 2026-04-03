from tkinter import *
from time import strftime, sleep
screen = Tk()
screen.title("CLOCK")
screen.geometry("700x600")
screen.resizable(True, True)
screen.attributes("-toolwindow", True)
screen.configure(bg="lightblue", border = "10", borderwidth = 5, relief = "ridge")
Label(screen, text = "Hour: ").grid(row = 0, column = 0)
h = Entry(screen, font = "Consolas 15")
h.grid(row = 1, column = 0)
h1 = h.get()
Label(screen, text = "Minute: ").grid(row = 0, column = 1)
m = Entry(screen, font = "Consolas 15")
m.grid(row = 1, column = 1)
m1 = m.get()
Label(screen, text = "Second: ").grid(row = 0, column = 2)
s = Entry(screen, font = "Consolas 15")
s.grid(row = 1, column = 2)
s1 = s.get()
def output():
    Label(screen, text = h1 + ":" + m1 + ":" +s1, font = "Consolas 44").grid(row = 3, column = 1) 
Button(screen, text = "Print", command = output).grid(pady = 20, row = 3, column = 1)
screen.mainloop()

#Can't print out the values or disable the entry box, only prints out the colons