import tkinter as tk
from tkinter import messagebox

CORRECT_USER = "admin"
CORRECT_PASS = "Python"

def login_verify():
    user = entry_user.get()
    parola = entry_pass.get()
    if user == CORRECT_USER and parola == CORRECT_PASS:
        messagebox.showinfo("Succes" ,"Login successful!")
    else:
        messagebox.showinfo("Failed", "Login failed!")

window = tk.Tk()
window.title("Autenthification process")
window.geometry("320x220")
window.resizable(False, False)

label_title = tk.Label(window, text="Welcome!", font = ("Arial", 16,"bold"))
label_title.pack(pady=10)

label_user = tk.Label(window, text="Username:")
label_user.pack()
entry_user = tk.Entry(window, width=25)
entry_user.pack(pady=5)

label_pass = tk.Label(window, text="Password:")
label_pass.pack()
entry_pass = tk.Entry(window, width=25, show="*")
entry_pass.pack(pady=5)

button_login = tk.Button(
    window,
    text = "Login",
    width = 15,
    bg = "#4CAF50",
    fg = "white",
    command = login_verify,
)
button_login.pack(pady = 15)

window.mainloop()