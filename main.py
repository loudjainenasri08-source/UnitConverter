# -*- coding: utf-8 -*-
"""
Created on Mon Jun  1 12:40:47 2026

@author: Matrix Computer
"""

from tkinter import *
import converter #36

window = Tk()
window.title("Unit Converter")
window.geometry("300*200")

entry = Entry(window)
entry.pack(pady=10)

result = Label(window, text="")
result.pack(pady=10)

def convert():
    value = float(entry.get())
    res_m = converter.cm_to_m(value)
    result.config(text=str(res_m) + "m")

Button(window, text="Convert",command=convert).pack() 

window.mainloop()   