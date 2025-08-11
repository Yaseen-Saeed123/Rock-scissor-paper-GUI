from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import random

choices = ["Rock", "Scissor", "Paper"]
user_score = 0
com_score = 0
def rps():
    global user_score, com_score  

    user_option = var.get()
    computer_choice = random.choice(choices)

    if user_option == "none":
        messagebox.showerror("Missing", "You must choose to play")
        return

    if user_option == computer_choice:
        pass  
    elif (
        (user_option == "Rock" and computer_choice == "Scissor") or
        (user_option == "Scissor" and computer_choice == "Paper") or
        (user_option == "Paper" and computer_choice == "Rock")
    ):
        user_score += 1
    else:
        com_score += 1

    messagebox.showinfo(
        "Result",
        f"Your choice: {user_option}\nComputer's choice: {computer_choice}\n\nScore: You {user_score} - {com_score} Computer"
    )

    var.set("none")
    if user_score == 5:
        win = messagebox.showinfo(title="You win", message="You win 😍😍")
        user_score = 0
        com_score = 0
        var.set("none")
    elif com_score == 5:
        win = messagebox.showinfo(title="You win", message="Computer wins 😍😍")
        user_score = 0
        com_score = 0
        var.set("none")
    return user_score, com_score

root = Tk()
root.title("Rock Scissor Paper")
root.resizable(0,0)
root.geometry("200x200")

label = Label(root, text="Rock scissor paper", font="Calibre 13 bold")
label_2 = Label(root, text="Enter your choice", font="Calibre 10 bold")
label.pack()
label_2.pack(pady=10)

var = StringVar()
var.set("none")
rock = ttk.Radiobutton(root, text="Rock", variable=var, value="Rock")
scissor = ttk.Radiobutton(root, text="Scissor", variable=var, value="Scissor")
paper = ttk.Radiobutton(root, text="Paper", variable=var, value="Paper")
rock.pack()
scissor.pack()
paper.pack()

btn = ttk.Button(root, text="See Result", command=rps)
btn.pack(pady=10)

root.mainloop()