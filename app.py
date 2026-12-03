print("Learner Success Desk")

from database import *

create_table()

for learner in accepted_learners:

    insert_learner(
        learner["learner_id"],
        learner["name"],
        learner["programme"],
        learner["mark"],
        learner["learner_type"],
        learner["status"],
        learner["fee"],
        learner["follow_up"]
    )
    
def add_learner():
    try:
        learner_id = entry_id.get()
        name = entry_name.get()
        programme = entry_programme.get()
        mark = int(entry_mark.get())
        learner_type = learner_type_var.get()
        reg_date = entry_date.get()

        if mark < 0 or mark > 100:
            raise ValueError

        add_record(
            learner_id,
            name,
            programme,
            mark,
            learner_type,
            reg_date
        )

        status_label.config(
            text="Learner added successfully",
            fg="green"
        )

        refresh_records()

    except ValueError:
        status_label.config(
            text="Quiz mark must be between 0 and 100",
            fg="red"
        )
        
        
def find_learner():
    learner_id = entry_id.get()

    learner = get_learner_by_id(learner_id)

    if learner:
        status_label.config(
            text="Learner found",
            fg="green"
        )
    else:
        status_label.config(
            text="Learner not found",
            fg="red"
        ) 
        
def update_mark():
    try:
        learner_id = entry_id.get()
        new_mark = int(entry_mark.get())

        update_learner_mark(
            learner_id,
            new_mark
        )

        status_label.config(
            text="Mark updated successfully",
            fg="green"
        )

        refresh_records()

    except:
        status_label.config(
            text="Update failed",
            fg="red"
        )            
        
def delete_learner():
    learner_id = entry_id.get()

    delete_record(learner_id)

    status_label.config(
        text="Record deleted",
        fg="green"
    )

    refresh_records()
    
def refresh_records():

    for row in tree.get_children():
        tree.delete(row)

    records = get_all_records()

    for record in records:
        tree.insert("", END, values=record)                  
        

if not learner_id:
    status_label.config(
        text="Learner ID is required",
        fg="red"
    )
    return

if mark < 0 or mark > 100:
    status_label.config(
        text="Quiz mark must be between 0 and 100",
        fg="red"
    )
    return

status_label.config(
    text="Learner added successfully",
    fg="green"
)

#Task 5
import random

secret_number = random.randint(1, 5)
attempts_left = 3
game_over = False

def new_game():
    global secret_number
    global attempts_left
    global game_over

    secret_number = random.randint(1, 5)
    attempts_left = 3
    game_over = False

    game_feedback.config(
        text="New game started! Guess a number from 1 to 5.",
        fg="blue"
    )

    guess_entry.delete(0, tk.END)
    
def check_guess():
    global attempts_left
    global game_over

    if game_over:
        game_feedback.config(
            text="Game finished. Click New Game.",
            fg="red"
        )
        return

    guess = guess_entry.get()

    try:
        guess = int(guess)

    except ValueError:
        game_feedback.config(
            text="Please enter a valid number.",
            fg="red"
        )
        return

    if guess < 1 or guess > 5:
        game_feedback.config(
            text="Guess must be between 1 and 5.",
            fg="red"
        )
        return

    attempts_left -= 1

    if guess == secret_number:

        game_feedback.config(
            text="Correct! You win!",
            fg="green"
        )

        game_over = True
        return

    elif guess < secret_number:

        feedback = "Too Low!"

    else:

        feedback = "Too High!"

    if attempts_left > 0:

        game_feedback.config(
            text=f"{feedback} Attempts left: {attempts_left}",
            fg="orange"
        )

    else:

        game_feedback.config(
            text=f"You lost! The number was {secret_number}",
            fg="red"
        )

        game_over = True  
                    
game_frame = tk.LabelFrame(
    root,
    text="Learning Break Challenge",
    padx=10,
    pady=10
)

game_frame.pack(
    fill="x",
    padx=10,
    pady=10
)   
tk.Label(
    game_frame,
    text="Guess the secret number (1-5)"
).pack()
guess_entry = tk.Entry(
    game_frame,
    width=20
)

guess_entry.pack(pady=5)

guess_button = tk.Button(
    game_frame,
    text="Submit Guess",
    command=check_guess
)

guess_button.pack(pady=5)

new_game_button = tk.Button(
    game_frame,
    text="New Game",
    command=new_game
)

new_game_button.pack(pady=5)

game_feedback = tk.Label(
    game_frame,
    text="Click New Game to begin.",
    font=("Arial", 10, "bold")
)

game_feedback.pack(pady=5)





