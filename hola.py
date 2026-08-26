from tkinter import Label, Entry, Button
import tkinter as tk
import random

def greet():
    name = i1.get().strip()

    if not name:
        name = "Edwin"

    l1.config(text = f"Hola {name}")

root = tk.Tk()

root.title('Hola')
root.geometry('400x350')

l1 = Label(root, text = 'Ingresa tu nombre')
l1.pack(pady = 5)

i1 = Entry(root, width = 20)
i1.pack(pady = 5)

submit = Button(root, text = 'Generar', command = greet)
submit.pack(pady = 10)

root.mainloop()