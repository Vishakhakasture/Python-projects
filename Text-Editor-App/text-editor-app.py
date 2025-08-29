import tkinter as tk
from tkinter import filedialog,messagebox

def new_file():
  text.delete(1.0,tk.END)

# whenever user wants to open any file so for that we can simply take the path 
# from filedialog and show it in messagebox
# and for opening file the default instruction will be .txt only

def open_file():
  file_path = filedialog.askopenfilename(defaultextension='.txt',filetypes=[("Text Files","*.txt")])
  if file_path:
    with open(file_path,'r') as file:
      text.delete(1.0,tk.END)
      text.insert(tk.END, file.read())

# this function will save the file 

def save_file():
  file_path = filedialog.asksaveasfilename(defaultextension='.txt',filetypes=[("Text Files","*.txt")])
  if file_path:
    with open(file_path,'w') as file:
      file.write(text.get(1.0,tk.END))
      messagebox.showinfo("Info","File saved successfully!")


root = tk.Tk()
root.title("Simple Text Editor")
root.geometry("800x600")

menu = tk.Menu(root)
root.config(menu=menu)
file_menu = tk.Menu(menu)
menu.add_cascade(label="File",menu=file_menu)
file_menu.add_command(label="New",command=new_file)
file_menu.add_command(label="Open",command=open_file)
file_menu.add_command(label="Save",command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit",command=root.quit)

# now we will create text widget that will in a root where we allow user to write their notes

text = tk.Text(root, wrap=tk.WORD, font=("Helvetika",12), fg="black")
text.pack(expand=tk.YES, fill=tk.BOTH)

root.mainloop()