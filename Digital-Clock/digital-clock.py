import tkinter as tk
# in python tkinter modules helps to create an GUI
from time import strftime
# time module in python gives functions related to time

root = tk.Tk()
root.title("Digital Clock")

def time():
  string = strftime('%H:%M:%S %p \n %D')
  label.config(text=string)
  label.after(1000,time) # because of this our function will get updated and give current time correctly

label = tk.Label(root, font=('calibri',50,'bold'), background='yellow', foreground='black')
label.pack(anchor='center')

time()
root.mainloop()