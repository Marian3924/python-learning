import tkinter as tk
import random

player_one = 0
player_two = 0

dice_faces = {
    1: "⚀",
    2: "⚁",
    3: "⚂",
    4: "⚃",
    5: "⚄",
    6: "⚅",
}

window = tk.Tk()
window.title("Dice Game")
window.geometry("600x600")
window.resizable(False, False)

def roll_dice():
    global player_one, player_two, label_winner

    d1_p1 = random.randint(1, 6)
    d2_p1 = random.randint(1,6)
    roll_one = d1_p1 +d2_p1

    d1_p2 = random.randint(1, 6)
    d2_p2 = random.randint(1,6)
    roll_two = d1_p2 + d2_p2

    p1_icons = f"{dice_faces[d1_p1]} {dice_faces[d2_p1]}"
    p2_icons = f"{dice_faces[d1_p2]} {dice_faces[d2_p2]}"
    label_dice.config(text=f"{p1_icons}    vs   {p2_icons}")

    if roll_one == roll_two:
        label_winner.config(text="Draw!", fg="orange")
    elif d1_p1 == 1 and d2_p1 == 1:
        label_winner.config(text="Player 1 made Braila!", fg="green")
        player_one += 1
    elif d1_p2 == 1 and d2_p2 == 1:
        label_winner.config(text="Player 2 made Braila!", fg="green")
        player_two += 1
    elif roll_one > roll_two:
        label_winner.config(text="Player 1 wins!", fg="green")
        player_one += 1
    else:
        label_winner.config(text="Player 2 wins!", fg="green")
        player_two += 1
    label_round_result.config(text=f"Player 1 rolled {roll_one} | Player 2 rolled {roll_two}", font=("Arial", 16))
    label_score.config(text=f"Player 1: {player_one}  |  Player 2: {player_two}")

def start_game():
    global label_score, label_round_result, button_roll, label_dice, label_winner
    button_start.pack_forget()
    exit_game.pack_forget()

    button_roll = tk.Button(window, text="ROLL THE DICE", font=("Arial", 16), command=roll_dice)
    button_roll.pack(pady=40)
    
    label_score = tk.Label(window, text = "Player 1: 0  |  Player 2: 0", font=("Arial", 20))
    label_score.pack(pady=20)
    
    label_round_result = tk.Label(window, text = "")
    label_round_result.pack(pady=20)

    label_dice = tk.Label(window, text="", font=("Arial", 50))
    label_dice.pack(pady=20)

    label_winner = tk.Label(window, text="", font=("Arial", 18, "bold"))
    label_winner.pack(pady=20)

    button_exit = tk.Button(window, text="EXIT", font=("Arial", 16), command=window.destroy)
    button_exit.pack(pady=40)

def show_menu():
    global button_start, exit_game
    label_age.pack_forget()
    entry_age.pack_forget()
    verify_button.pack_forget()
    label_message.pack_forget()

    button_start = tk.Button(window, text="START GAME", font=("Arial", 16), command=start_game)
    button_start.pack(side="top", pady=40)

    exit_game= tk.Button(window, text="EXIT", font=("Arial", 16), command=window.destroy)
    exit_game.pack(side="top", pady=0)

def verify_age():
    input_text = entry_age.get()

    try:
        age = int(input_text)

        if age >= 18:
            label_message.config(text = "You are over 18. Enjoy the game!", fg="green")
            show_menu()
        elif age > 0:
            label_message.config(text = "You are under 18. Access prohibited!")
        else:
            label_message.config(text="Please enter a valid age.")
    except ValueError:
        label_message.config(text="Please enter just figures", fg="red")

label_age = tk.Label(window, text="Enter your age: ", font=("Arial", 14))
label_age.pack(pady=(190, 5))

entry_age = tk.Entry(window, font=("Arial", 14))
entry_age.pack(side="top", pady=0)

verify_button = tk.Button(window, text="Verify the age", font=("Arial", 14), command=verify_age)
verify_button.pack(pady=20)

label_message = tk.Label(window, text="", font=("Arial", 14))
label_message.pack(pady=20)

window.mainloop() 