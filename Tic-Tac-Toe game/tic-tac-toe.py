# the tkinter module in python helps to create an GUI
import tkinter as tk
from tkinter import messagebox

# this check_winner() will give winner
def check_winner():
  for combo in [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]:
    if buttons[combo[0]]["text"] == buttons[combo[1]]["text"] == buttons[combo[2]]["text"] != "":
      buttons[combo[0]].config(bg="green")
      buttons[combo[1]].config(bg="green")
      buttons[combo[2]].config(bg="green")
      messagebox.showinfo("Tic-Tac-Toe", f"Player {buttons[combo[0]]["text"]} wins!")
      root.quit()

# this button_click if user click on any button then we will assign it as currrent player symbol

def button_click(index):
  if buttons[index]["text"] == "" and not winner:
    buttons[index]["text"] = current_player
    check_winner()
    toggle_player()

# toggle_player() it will change current_player and we will use 
# global keyword that will help us to modify current_player in function
# then we will change current player from X to O or O to X

def toggle_player():
  global current_player
  current_player = "X" if current_player == "O" else "O"
  label.config(text=f"Player {current_player}'s turn" )


root = tk.Tk()
root.title("Tic-Tac_Toe")
# now we will create 9 buttons by using list button for game the text font will be medium and width and heght 6 or 2
# in command prompt we will give one lambda function that will call button_click() and it will give it index
# lambda function is an anonymous function that is written in one line

buttons = [tk.Button(root, text="", font=("normal",25), width=6, height=2, command=lambda i=i: button_click(i)) for i in range(9)]
# now we will arrange this button in grid like 3x3 shape and we will use enumerate function for this
# that will give index of each button 
# then we wil use grid method which will set button in row and column
# we will calculate row and button using index

for i, button in enumerate(buttons):
  button.grid(row=i // 3, column= i % 3)

# now we will create current_player variable that will be X or O

current_player = "X"

# now we will create winner variable that will be true or false it will state us game is going on or not

winner = False

# now we will create label widget that will tell user which one's move 

label = tk.Label(root, text = f"Player {current_player}'s turn", font=("normal",16))

# now we will arrange this label in grid so it will show below the button and we will use grid for it row - 3 colspam - 3

label.grid(row=3, column=0, columnspan=3)

# now we will run root method by using main loop so it willl show in screen will handle user input

root.mainloop()
