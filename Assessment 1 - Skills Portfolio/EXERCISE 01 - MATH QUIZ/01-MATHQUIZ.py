from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import os
import random

# ----------------------------
#         FILE PATHS
# ----------------------------
# These file paths point to the images stored in the IMAGES folder. Keeping the paths
# together makes it easier to find and update an image if the design changes.
icon_path = os.path.join(os.path.dirname(__file__),
                         "IMAGES",
                         "PlantIcon.ico"
                         )

background_v1_path = os.path.join(os.path.dirname(__file__),
                                  "IMAGES",
                                  "BackgroundV1.png"
                                  )

background_v2_path = os.path.join(os.path.dirname(__file__),
                                  "IMAGES",
                                  "BackgroundV2.png"
                                  )

background_v3_path = os.path.join(os.path.dirname(__file__),
                                  "IMAGES",
                                  "BackgroundV3.png"
                                  )

background_v4_path = os.path.join(os.path.dirname(__file__),
                                  "IMAGES",
                                  "BackgroundV4.png"
                                  )

background_v5_path = os.path.join(os.path.dirname(__file__),
                                  "IMAGES",
                                  "BackgroundV5.png"
                                  )

button_v1_path = os.path.join(os.path.dirname(__file__),
                              "IMAGES",
                              "ButtonV1.png"
                              )

next_button_path = os.path.join(os.path.dirname(__file__),
                                "IMAGES",
                                "NextButton.png"
                                )

back_button_path = os.path.join(os.path.dirname(__file__),
                                "IMAGES",
                                "BackButton.png"
                                )

mechanics_math_path = os.path.join(os.path.dirname(__file__),
                                   "IMAGES",
                                   "MechanicsMath.png"
                                   )

mechanics_coin_path = os.path.join(os.path.dirname(__file__),
                                   "IMAGES",
                                   "MechanicsCoin.png"
                                   )

mechanics_tree_path = os.path.join(os.path.dirname(__file__),
                                   "IMAGES",
                                   "MechanicsTree.png"
                                   )

difficulty_button_path = os.path.join(os.path.dirname(__file__),
                                      "IMAGES",
                                      "DifficultyButton.png"
                                      )

settings_container_path = os.path.join(os.path.dirname(__file__),
                                       "IMAGES",
                                       "SettingsContainer.png"
                                       )

apple_tree_path = os.path.join(os.path.dirname(__file__),
                               "IMAGES",
                               "TreeApple.png"
                               )

avocado_tree_path = os.path.join(os.path.dirname(__file__),
                                 "IMAGES",
                                 "TreeAvocado.png"
                                 )

orange_tree_path = os.path.join(os.path.dirname(__file__),
                                "IMAGES",
                                "TreeOrange.png"
                                )

status_seed_path = os.path.join(os.path.dirname(__file__),
                                "IMAGES",
                                "StatusSeed.png"
                                )

status_sprout_path = os.path.join(os.path.dirname(__file__),
                                  "IMAGES",
                                  "StatusSprout.png"
                                  )

status_seedling_path = os.path.join(os.path.dirname(__file__),
                                    "IMAGES",
                                    "StatusSeedling.png"
                                    )

status_sapling_path = os.path.join(os.path.dirname(__file__),
                                   "IMAGES",
                                   "StatusSapling.png"
                                   )

status_tree_path = os.path.join(os.path.dirname(__file__),
                                "IMAGES",
                                "StatusTree.png"
                                )

button_v3_path = os.path.join(os.path.dirname(__file__),
                              "IMAGES",
                              "ButtonV3.png"
                              )

button_v2_path = os.path.join(os.path.dirname(__file__),
                              "IMAGES",
                              "ButtonV2.png"
                              )

# ----------------------------
#       FRAME NAVIGATION
# ----------------------------
# These functions control navigation between the different screens. The switch_to_frame
# function raises the selected frame so it appears above the others, while each display
# function provides a simple way to open a particular screen.
def switch_to_frame(frame, page_name):
    global current_page
    current_page = page_name
    frame.tkraise()

def display_menu():
    switch_to_frame(menu_frame, "menu")

def display_mechanics():
    switch_to_frame(mechanics_frame, "mechanics")

def display_difficulty():
    switch_to_frame(difficulty_frame, "difficulty")

def display_settings():
    switch_to_frame(settings_frame, "settings")

def display_tree():
    switch_to_frame(tree_frame, "tree")

def display_quiz():
    switch_to_frame(quiz_frame, "quiz")

def display_results():
    switch_to_frame(results_frame, "results")

# ----------------------------
#         MAIN WINDOW
# ----------------------------
root = Tk()
root.title("Bloom Quest")
root.geometry("800x600")
root.resizable(False, False)

root.iconbitmap(icon_path)

# ----------------------------
#       GAME VARIABLES
# ----------------------------
# These variables store the player's selections, quiz progress, and current question.
# They are updated as the player moves through the setup screens and answers questions.
selected_difficulty = None
selected_tree = None
current_question = 0
score = 0
coins = 0
correct_answers = 0
hints_remaining = 0
time_remaining = 0
current_answer = 0
current_operation = ""
question_active = False
quiz_paused = False
timer_job = None
next_question_job = None
attempt = 1
hint_used_on_question = False

# Tkinter variables connect the settings checkboxes to the game's logic.
addition_var = BooleanVar(value=True)
subtraction_var = BooleanVar(value=True)
multiplication_var = BooleanVar(value=True)
division_var = BooleanVar(value=False)
timer_var = BooleanVar(value=False)
hint_var = BooleanVar(value=False)

# Each difficulty uses a different number range when random questions are generated.
difficulty_ranges = {
    "Easy": (0, 9),
    "Moderate": (10, 99),
    "Advanced": (1000, 9999)
}

growth_names = ["Seed", "Sprout", "Seedling", "Sapling", "Tree"]
growth_images = []


# ----------------------------
#       PLAYER SELECTIONS
# ----------------------------
# These functions remember the selected difficulty and tree. The selected option is
# also highlighted so the player can easily identify their current choice.
def select_difficulty(level):
    # Saves the chosen difficulty and gives the selected card a clear highlighted border.
    global selected_difficulty
    selected_difficulty = level

    for button, button_level in [
        (easy_button, "Easy"),
        (moderate_button, "Moderate"),
        (advanced_button, "Advanced")
    ]:
        if button_level == level:
            button.config(
                relief="sunken",
                bd=5,
                highlightbackground="#244D20",
                highlightcolor="#244D20"
            )
        else:
            button.config(
                relief="raised",
                bd=1,
                highlightthickness=0
            )


def select_tree(tree_name):
    # Saves the chosen tree and highlights it so the player can see which one is selected.
    global selected_tree
    selected_tree = tree_name

    for button, button_name in [
        (apple_tree, "Apple"),
        (avocado_tree, "Avocado"),
        (orange_tree, "Orange")
    ]:
        if button_name == tree_name:
            button.config(
                relief="sunken",
                bd=5,
                highlightthickness=4,
                highlightbackground="#244D20",
                highlightcolor="#244D20"
            )
        else:
            button.config(
                relief="raised",
                bd=1,
                highlightthickness=0
            )


def continue_from_difficulty():
    # Prevents the player from leaving this screen until a difficulty has been selected.
    if selected_difficulty is None:
        messagebox.showwarning(
            "Choose a Difficulty",
            "Please select the difficulty level you would like to play before continuing."
        )
        return

    display_settings()


def confirm_start_quiz():
    # Checks that a tree has been selected and asks for confirmation before starting.
    if selected_tree is None:
        messagebox.showwarning(
            "Choose a Tree",
            "Please select the tree you would like to grow before continuing."
        )
        return

    operations_list = get_selected_operations()
    operations_text = ", ".join(operations_list) if operations_list else "None"
    difficulty_text = selected_difficulty if selected_difficulty else "None"
    timer_status = f"Enabled ({timer_spinbox.get()}s)" if timer_var.get() else "Off"
    hint_status = f"Enabled ({hint_spinbox.get()})" if hint_var.get() else "Off"

    answer = messagebox.askyesno(
        "Start Bloom Quest",
        f"You have selected the following settings.\n\n"
        f"Difficulty: {difficulty_text}\n"
        f"Operations: {operations_text}\n"
        f"Timer: {timer_status}\n"
        f"Hints: {hint_status}\n"
        f"Tree: {selected_tree}\n\n"
        "Are you ready to start your Math Quiz?"
    )

    if answer:
        start_quiz()


def leave_quiz():
    # Confirms that the player wants to leave and lose the progress from this round.
    answer = messagebox.askyesno(
        "Leave the Quiz?",
        "Are you sure you want to leave? Your score and quiz progress will be lost."
    )

    if answer:
        cancel_timer()
        cancel_next_question()
        display_tree()


# ----------------------------
#     SETTINGS VALIDATION
# ----------------------------
# This function gathers the operations selected in Settings. It is used when creating
# questions and prevents the quiz from starting if the player has not selected an operation.
def get_selected_operations():
    operations = []

    if addition_var.get():
        operations.append("+")
    if subtraction_var.get():
        operations.append("-")
    if multiplication_var.get():
        operations.append("×")
    if division_var.get():
        operations.append("÷")

    return operations


# ----------------------------
#         QUIZ SETUP
# ----------------------------
# This function resets the previous round and reads the selected settings before the
# first question appears. It also sets the number of hints available for the new round.
def start_quiz():
    global current_question, score, coins, correct_answers
    global hints_remaining, quiz_paused, question_active, attempt, hint_used_on_question

    if not get_selected_operations():
        messagebox.showwarning(
            "No Operations Selected",
            "Please select at least one maths operation in Settings."
        )
        display_settings()
        return

    cancel_timer()
    cancel_next_question()
    current_question = 0
    score = 0
    coins = 0
    correct_answers = 0
    quiz_paused = False
    question_active = False
    attempt = 1
    hint_used_on_question = False
    hints_remaining = int(hint_spinbox.get()) if hint_var.get() else 0

    pause_button.config(text="Pause")
    update_quiz_status()
    update_tree_growth()
    display_quiz()
    generate_question()


# ----------------------------
#     QUESTION GENERATION
# ----------------------------
# This function randomly chooses one of the enabled operations and creates a question
# using the number range for the selected difficulty. Division questions have whole answers.
def generate_question():
    global current_question, current_answer, current_operation
    global question_active, time_remaining, attempt, hint_used_on_question

    if current_question >= 10:
        finish_quiz()
        return

    minimum, maximum = difficulty_ranges[selected_difficulty]
    current_operation = random.choice(get_selected_operations())

    if current_operation == "÷":
        # Choosing the divisor and answer first guarantees an exact division question.
        divisor = random.randint(max(1, minimum), maximum)
        current_answer = random.randint(max(1, minimum), maximum)
        first_number = divisor * current_answer
        second_number = divisor
    else:
        first_number = random.randint(minimum, maximum)
        second_number = random.randint(minimum, maximum)

        if current_operation == "+":
            current_answer = first_number + second_number
        elif current_operation == "-":
            # The numbers are swapped when needed to avoid negative subtraction answers.
            if second_number > first_number:
                first_number, second_number = second_number, first_number
            current_answer = first_number - second_number
        else:
            current_answer = first_number * second_number

    current_question += 1
    attempt = 1
    hint_used_on_question = False
    question_counter.config(text=f"Question {current_question} / 10")
    question_label.config(text=f"{first_number} {current_operation} {second_number} = ?")
    answer_entry.delete(0, END)
    feedback_label.config(text="")
    question_active = True

    # The countdown is restarted for each question only when the timer is enabled.
    if timer_var.get():
        time_remaining = int(timer_spinbox.get())
        update_timer_display()
        run_timer()
    else:
        quiz_time_label.config(text="Time\nOff")


# ----------------------------
#       NEXT QUESTION
# ----------------------------
# This helper safely advances to the next question after the feedback delay.
def advance_to_next_question():
    global next_question_job
    next_question_job = None

    if current_page == "quiz":
        generate_question()


# ----------------------------
#       ANSWER CHECKING
# ----------------------------
# This function validates the player's entry and compares it with the correct answer.
# A correct answer earns 10 points and one coin; an incorrect answer can be tried again.
def check_answer():
    # Checks the answer and rewards 10 points on the first attempt or 5 on the second.
    global score, coins, correct_answers, question_active, attempt, next_question_job

    if not question_active or quiz_paused:
        return

    entered_answer = answer_entry.get().strip()
    if not entered_answer:
        feedback_label.config(text="Please enter an answer.")
        answer_entry.focus_set()
        return

    try:
        player_answer = int(entered_answer)
    except ValueError:
        feedback_label.config(text="Please enter a whole number.")
        answer_entry.delete(0, END)
        answer_entry.focus_set()
        return

    if player_answer == current_answer:
        points_earned = 10 if attempt == 1 else 5
        if hint_used_on_question:
            points_earned = min(points_earned, 5)
        score += points_earned
        coins += 1
        correct_answers += 1
        question_active = False
        cancel_timer()

        feedback_label.config(
            text=f"Correct! You earned {points_earned} points and 1 coin."
        )
        update_quiz_status()
        update_tree_growth()

        # A short delay lets the player read the feedback before the next question.
        next_question_job = root.after(900, advance_to_next_question)

    elif attempt == 1:
        # The player gets one more chance after their first incorrect answer.
        attempt = 2
        feedback_label.config(text="Not quite! Try one more time for 5 points.")
        answer_entry.delete(0, END)
        answer_entry.focus_set()

    else:
        # No points are awarded when both attempts are incorrect.
        question_active = False
        cancel_timer()
        messagebox.showinfo(
            "Incorrect Answer",
            f"That was your second attempt. The correct answer was {current_answer}."
        )
        next_question_job = root.after(500, advance_to_next_question)


# ----------------------------
#       TIMER FUNCTIONS
# ----------------------------
# These functions run the optional countdown. When the timer reaches zero, the answer
# is revealed and the game automatically moves on to the next question.
def run_timer():
    global timer_job

    if question_active and not quiz_paused and timer_var.get():
        if time_remaining <= 0:
            time_out()
        else:
            timer_job = root.after(1000, count_down)


def count_down():
    global time_remaining, timer_job
    timer_job = None
    time_remaining -= 1
    update_timer_display()

    if time_remaining <= 0:
        time_out()
    else:
        run_timer()


def update_timer_display():
    quiz_time_label.config(text=f"Time\n{time_remaining}")


def cancel_timer():
    global timer_job

    if timer_job is not None:
        root.after_cancel(timer_job)
        timer_job = None


def cancel_next_question():
    # Stops a delayed question from appearing after the player has left the quiz.
    global next_question_job

    if next_question_job is not None:
        root.after_cancel(next_question_job)
        next_question_job = None


def time_out():
    # Ends the current question when the timer reaches zero, without awarding points.
    global question_active, next_question_job

    if not question_active:
        return

    question_active = False
    cancel_timer()
    feedback_label.config(text=f"Time's up! The answer was {current_answer}.")
    next_question_job = root.after(1200, advance_to_next_question)


# ----------------------------
#       PAUSE AND HINTS
# ----------------------------
# This function pauses the current question and stops its timer. Pressing the button
# again resumes the question and continues the countdown from the remaining time.
def toggle_pause():
    global quiz_paused

    if not question_active:
        return

    quiz_paused = not quiz_paused

    if quiz_paused:
        cancel_timer()
        pause_button.config(text="Resume")
        feedback_label.config(text="Quiz paused.")
    else:
        pause_button.config(text="Pause")
        feedback_label.config(text="")
        if timer_var.get():
            run_timer()


# This function provides a clue for the current operation and uses one hint from the
# player's selected hint allowance. It does not reveal the answer directly.
def give_hint():
    # Uses one available hint and reveals some answer digits while hiding the rest.
    global hints_remaining, hint_used_on_question

    if not question_active or quiz_paused:
        return
    if not hint_var.get():
        feedback_label.config(text="Hints are turned off in Settings.")
        return
    if hints_remaining <= 0:
        feedback_label.config(text="You have no hints remaining.")
        return

    hints_remaining -= 1
    hint_used_on_question = True
    answer_text = str(abs(current_answer))
    digits = list(answer_text)

    # Reveal roughly half of the digits, while keeping at least one digit hidden.
    reveal_count = max(1, len(digits) // 2)
    reveal_positions = set(random.sample(range(len(digits)), reveal_count))

    masked_answer = "".join(
        digit if index in reveal_positions else "?"
        for index, digit in enumerate(digits)
    )

    sign = "-" if current_answer < 0 else ""
    feedback_label.config(
        text=f"Hint: The answer looks like {sign}({masked_answer}). "
             f"{hints_remaining} hints left."
    )


# ----------------------------
#    SCORE AND TREE GROWTH
# ----------------------------
# This function refreshes the score, selected tree, and growth-stage labels during play.
def update_quiz_status():
    quiz_score_label.config(text=f"Score\n{score}")
    quiz_fruit_label.config(text=f"Tree\n{selected_tree or 'None'}")
    quiz_growth_label.config(text=f"Growth\n{growth_names[get_growth_stage()]}")


# This function converts the score into one of the five tree stages.
def get_growth_stage():
    # The tree changes image at each 20-point milestone.
    # The five available images are Seed, Sprout, Seedling, Sapling, and Tree.
    if score >= 80:
        return 4
    if score >= 60:
        return 3
    if score >= 40:
        return 2
    if score >= 20:
        return 1
    return 0


# This function changes the tree image on both the Quiz and Results screens to match
# the growth stage reached by the player.
def update_tree_growth():
    if not growth_images:
        return

    stage = get_growth_stage()
    image = growth_images[stage]

    if "quiz_tree_status" in globals():
        quiz_tree_status.config(image=image)
        quiz_tree_status.image = image

    if "results_tree_image" in globals():
        results_tree_image.config(image=image)
        results_tree_image.image = image


# ----------------------------
#     RESULTS AND GRADING
# ----------------------------
# This function calculates a grade and feedback message from the final score.
def calculate_grade():
    if score >= 90:
        return "A", "Excellent work! Your tree has grown beautifully."
    if score >= 80:
        return "B", "Great job! You answered most questions correctly."
    if score >= 70:
        return "C", "Good effort! Keep practicing your maths skills."
    if score >= 60:
        return "D", "You are making progress. Keep trying!"
    return "Keep Practicing", "Every attempt helps you learn.!"


# This function stops the timer, updates the final score and tree information, and
# displays the Results screen after the tenth question has been completed.
def finish_quiz():
    global question_active, quiz_paused

    question_active = False
    quiz_paused = False
    cancel_timer()

    grade, comment = calculate_grade()
    results_score_label.config(text=f"Score: {score}")
    results_grade_label.config(text=f"Grade: {grade}")
    results_comment_label.config(text=f"{comment}\nCoins: {coins}")
    results_fruit_label.config(text=f"Tree\n{selected_tree or 'None'}")
    results_growth_label.config(text=f"Growth\n{growth_names[get_growth_stage()]}")

    update_tree_growth()
    display_results()


# ----------------------------
#       REPLAY
# ----------------------------
# This function stops any remaining timer activity and returns the player to the
# difficulty screen, where they can begin another round.
def replay_quiz():
    cancel_timer()
    display_difficulty()


# ----------------------------
#       IMAGE LOADING
# ----------------------------
# The images are opened and resized here before being placed onto the game's screens.
# The background images provide the visual design for each screen, while the other images
# are used for buttons, instructions, tree choices, and the tree's growth stages.
bg_v1 = Image.open(background_v1_path)
bg_v1 = bg_v1.resize((800, 600), Image.Resampling.LANCZOS)

bg_v2 = Image.open(background_v2_path)
bg_v2 = bg_v2.resize((800, 600), Image.Resampling.LANCZOS)

bg_v31 = Image.open(background_v3_path)
bg_v31 = bg_v31.resize((800, 600), Image.Resampling.LANCZOS)

bg_v32 = Image.open(background_v3_path)
bg_v32 = bg_v32.resize((800, 600), Image.Resampling.LANCZOS)

bg_v33 = Image.open(background_v3_path)
bg_v33 = bg_v33.resize((800, 600), Image.Resampling.LANCZOS)

bg_v4 = Image.open(background_v4_path)
bg_v4 = bg_v4.resize((800, 600), Image.Resampling.LANCZOS)

bg_v5 = Image.open(background_v5_path)
bg_v5 = bg_v5.resize((800, 600), Image.Resampling.LANCZOS)

# These images are used as the designs for the navigation buttons and other reusable
# interface elements, keeping the appearance of the buttons consistent throughout the game.
button_v1 = ImageTk.PhotoImage(
    Image.open(button_v1_path).resize((210, 46))
)

next_button_img = ImageTk.PhotoImage(
    Image.open(next_button_path).resize((46, 30))
)

back_button_img = ImageTk.PhotoImage(
    Image.open(back_button_path).resize((50, 30))
)

# These illustrations are displayed on the Mechanics screen to explain the three main
# parts of the game: answering maths questions, earning coins for correct answers, and
# using those coins to help the player's tree grow.
math_img = ImageTk.PhotoImage(
    Image.open(mechanics_math_path).resize((220, 250))
)

coin_img = ImageTk.PhotoImage(
    Image.open(mechanics_coin_path).resize((220, 250))
)

mechanics_tree_img = ImageTk.PhotoImage(
    Image.open(mechanics_tree_path).resize((220, 250))
)

difficulty_button_img = ImageTk.PhotoImage(
    Image.open(difficulty_button_path).resize((220, 250))
)

settings_container_img = ImageTk.PhotoImage(
    Image.open(settings_container_path).resize((340, 250))
)

# These images represent the three tree types available for the player to choose from
# before beginning the quiz. The selected tree will be shown during the game.
apple_img = ImageTk.PhotoImage(
    Image.open(apple_tree_path).resize((220, 250))
)

avocado_img = ImageTk.PhotoImage(
    Image.open(avocado_tree_path).resize((220, 250))
)

orange_img = ImageTk.PhotoImage(
    Image.open(orange_tree_path).resize((220, 250))
)

# These images represent the tree's five growth stages, from a seed to a fully grown tree.
# The appropriate image can be displayed as the player makes progress in the quiz.
seed_img = ImageTk.PhotoImage(
    Image.open(status_seed_path).resize((150, 220))
)

sprout_img = ImageTk.PhotoImage(
    Image.open(status_sprout_path).resize((160, 210))
)

seedling_img = ImageTk.PhotoImage(
    Image.open(status_seedling_path).resize((160, 210))
)

sapling_img = ImageTk.PhotoImage(
    Image.open(status_sapling_path).resize((160, 210))
)

mature_tree_img = ImageTk.PhotoImage(
    Image.open(status_tree_path).resize((160, 210))
)

growth_images = [seed_img, sprout_img, seedling_img, sapling_img, mature_tree_img]

button_v3 = ImageTk.PhotoImage(
    Image.open(button_v3_path).resize((80, 46))
)

button_v2 = ImageTk.PhotoImage(
    Image.open(button_v2_path).resize((180, 46))
)

# ----------------------------
#         MENU FRAME
# ----------------------------
# This is the welcome screen for Bloom Quest. It displays the game title and subtitle,
# along with the Play button to begin the game and the Quit button to close the application.
menu_frame = Frame(root)
menu_frame.place(x=0, y=0, width=800, height=600)

background_v1_img = ImageTk.PhotoImage(bg_v1)
menu_background = Label(menu_frame, image=background_v1_img)
menu_background.place(x=0, y=0, relwidth=1, relheight=1)

# These labels make up the welcome message by displaying the introductory heading,
# the Bloom Quest title, and the short subtitle describing the game's aim.
menu_top_heading = Label(
    menu_frame,
    text="Embark on the",
    font=("Hitchcut", 26),
    bg="#FFF1E1"
)
menu_top_heading.place(x=266, y=114)

menu_middle_heading = Label(
    menu_frame,
    text="Bloom Quest",
    font=("Hitchcut", 34),
    bg="#FFF1E1"
)
menu_middle_heading.place(x=250, y=146)

menu_bottom_heading = Label(
    menu_frame,
    text="Solve Equations. Plant Trees.",
    font=("Tallow Sans TC", 18, "bold"),
    bg="#FFF1E1"
)
menu_bottom_heading.place(x=294, y=228)

menu_top_heading.tkraise()

# This button starts the game by taking the player from the welcome screen to the
# Mechanics screen, where the rules and main gameplay steps are explained.
menu_play_button = Button(
    menu_frame,
    image=button_v1,
    text="Play",
    font=("Tallow Sans TC", 16, "bold"),
    activebackground="#31465B",
    bg="#31465B",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=display_mechanics
)
menu_play_button.place(x=292, y=350, width=210, height=46)

# This button ends the game by closing the main Tkinter window.
menu_quit_button = Button(
    menu_frame,
    image=button_v1,
    text="Quit",
    font=("Tallow Sans TC", 16, "bold"),
    activebackground="#80B159",
    bg="#80B159",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=root.destroy
)
menu_quit_button.place(x=292, y=420, width=210, height=46)

# ----------------------------
#       MECHANICS FRAME
# ----------------------------
# This screen introduces the rules of Bloom Quest and explains the main gameplay cycle.
# It gives the player an overview of answering maths questions, earning coins, and using
# those coins to help their chosen tree grow.
mechanics_frame = Frame(root)
mechanics_frame.place(x=0, y=0, width=800, height=600)

background_v2_img = ImageTk.PhotoImage(bg_v2)
mechanics_background = Label(mechanics_frame, image=background_v2_img)
mechanics_background.place(x=0, y=0, relwidth=1, relheight=1)

mechanics_top_heading = Label(
    mechanics_frame,
    text="Quest",
    font=("Hitchcut", 48),
    bg="#FFF1E1"
)
mechanics_top_heading.place(x=106, y=106)

mechanics_bottom_heading = Label(
    mechanics_frame,
    text="Mechanics",
    font=("Hitchcut", 30),
    bg="#FFF1E1"
)
mechanics_bottom_heading.place(x=96, y=172)

# This explanation gives the player the information needed before starting the quiz,
# including the available settings, the number of questions, and how correct answers
# reward coins that contribute towards growing the chosen tree.
mechanics_explanation = Label(
    mechanics_frame,
    text=("The goal of this quest is to grow a tree by solving math\n"
          "questions. You will be given the option to pick your\n"
          "difficulty level, math operations, settings such as timers\n"
          "and hints, and your chosen tree. The quiz contains 10\n"
          "questions. Correct answers reward you with coins that are\n"
          "spent on items that nurture your tree from a small sapling\n"
          "into a thriving plant!"),
    font=("Roboto", 9, "bold"),
    bg="#FFF1E1",
    justify="left"
)
mechanics_explanation.place(x=370, y=110)

# These three illustrations and their captions provide a visual summary of the game's
# main steps. They show that the player solves maths questions, earns coins for correct
# answers, and uses their progress to grow a tree.
mechanics_math = Label(
    mechanics_frame,
    image=math_img,
    bg="#85BB59",
    borderwidth=0
)
mechanics_math.place(x=54, y=276)

mechanics_math_label = Label(
    mechanics_frame,
    text="Solve Math",
    font=("Tallow Sans TC", 18, "bold"),
    bg="#FFF1E1"
)
mechanics_math_label.place(x=120, y=460)

mechanics_coin = Label(
    mechanics_frame,
    image=coin_img,
    bg="#85BB59",
    borderwidth=0
)
mechanics_coin.place(x=290, y=276)

mechanics_coin_label = Label(
    mechanics_frame,
    text="Earn Coin",
    font=("Tallow Sans TC", 18, "bold"),
    bg="#FFF1E1"
)
mechanics_coin_label.place(x=366, y=460)

mechanics_tree = Label(
    mechanics_frame,
    image=mechanics_tree_img,
    bg="#85BB59",
    borderwidth=0
)
mechanics_tree.place(x=526, y=276)

mechanics_tree_label = Label(
    mechanics_frame,
    text="Grow Tree",
    font=("Tallow Sans TC", 18, "bold"),
    bg="#FFF1E1"
)
mechanics_tree_label.place(x=600, y=460)

# These navigation buttons let the player continue to the difficulty selection screen
# or go back to the welcome menu without closing the game.
mechanics_next_button = Button(
    mechanics_frame,
    image=next_button_img,
    activebackground="#6CA4B5",
    bg="#6CA4B5",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=display_difficulty
)
mechanics_next_button.place(x=694, y=36)

mechanics_back_button = Button(
    mechanics_frame,
    image=back_button_img,
    activebackground="#85BB59",
    bg="#85BB59",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=display_menu
)
mechanics_back_button.place(x=54, y=36)

# ----------------------------
#      DIFFICULTY FRAME
# ----------------------------
# This screen presents the three difficulty levels available in Bloom Quest. Each option
# explains the number range used for its questions so the player can choose a suitable
# level before moving on to the settings.
difficulty_frame = Frame(root)
difficulty_frame.place(x=0, y=0, width=800, height=600)

background_v3_img1 = ImageTk.PhotoImage(bg_v31)
difficulty_background = Label(difficulty_frame, image=background_v3_img1)
difficulty_background.place(x=0, y=0, relwidth=1, relheight=1)

difficulty_top_heading = Label(
    difficulty_frame,
    text="Difficulty",
    font=("Hitchcut", 34),
    bg="#FFF1E1"
)
difficulty_top_heading.place(x=290, y=114)

difficulty_bottom_heading = Label(
    difficulty_frame,
    text="Selection",
    font=("Hitchcut", 42),
    bg="#FFF1E1"
)
difficulty_bottom_heading.place(x=266, y=156)

difficulty_top_heading.tkraise()

# These are the difficulty buttons, allowing users to pick from easy, moderate, or advanced,
# showing the number of digits used in each difficulty level. The descriptions underneath
# explain the number range that the player can expect when answering questions.
easy_button = Button(
    difficulty_frame,
    image=difficulty_button_img,
    activebackground="#85BB59",
    bg="#85BB59",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=lambda: select_difficulty("Easy")
)
easy_button.place(x=54, y=276)

easy_heading = Label(
    difficulty_frame,
    text="Easy",
    font=("Hitchcut", 20),
    bg="#FFF1E1"
)
easy_heading.place(x=128, y=324)

easy_description = Label(
    difficulty_frame,
    text="These numbers \nare single digits \n(0-9)",
    font=("Tallow Sans TC", 18, "bold"),
    bg="#FFF1E1"
)
easy_description.place(x=104, y=390)

moderate_button = Button(
    difficulty_frame,
    image=difficulty_button_img,
    activebackground="#85BB59",
    bg="#85BB59",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=lambda: select_difficulty("Moderate")
)
moderate_button.place(x=290, y=276)

moderate_heading = Label(
    difficulty_frame,
    text="Moderate",
    font=("Hitchcut", 20),
    bg="#FFF1E1"
)
moderate_heading.place(x=330, y=324)

moderate_description = Label(
    difficulty_frame,
    text="These numbers \nare double digits \n(10-99)",
    font=("Tallow Sans TC", 18, "bold"),
    bg="#FFF1E1"
)
moderate_description.place(x=338, y=390)

advanced_button = Button(
    difficulty_frame,
    image=difficulty_button_img,
    activebackground="#85BB59",
    bg="#85BB59",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=lambda: select_difficulty("Advanced")
)
advanced_button.place(x=526, y=276)

advanced_heading = Label(
    difficulty_frame,
    text="Advanced",
    font=("Hitchcut", 20),
    bg="#FFF1E1"
)
advanced_heading.place(x=566, y=324)

advanced_description = Label(
    difficulty_frame,
    text="These numbers \nare four digits \n(1000-9999)",
    font=("Tallow Sans TC", 18, "bold"),
    bg="#FFF1E1"
)
advanced_description.place(x=580, y=390)

difficulty_next_button = Button(
    difficulty_frame,
    image=next_button_img,
    activebackground="#6CA4B5",
    bg="#6CA4B5",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=continue_from_difficulty
)
difficulty_next_button.place(x=694, y=36)

difficulty_back_button = Button(
    difficulty_frame,
    image=back_button_img,
    activebackground="#85BB59",
    bg="#85BB59",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=display_mechanics
)
difficulty_back_button.place(x=54, y=36)

# ----------------------------
#       SETTINGS FRAME
# ----------------------------
# This screen allows the player to customise the quiz before it begins. They can choose
# which maths operations may appear and decide whether to enable the timer and hints.
settings_frame = Frame(root)
settings_frame.place(x=0, y=0, width=800, height=600)

background_v3_img2 = ImageTk.PhotoImage(bg_v32)
settings_background = Label(settings_frame, image=background_v3_img2)
settings_background.place(x=0, y=0, relwidth=1, relheight=1)

settings_top_heading = Label(
    settings_frame,
    text="Settings",
    font=("Hitchcut", 34),
    bg="#FFF1E1"
)
settings_top_heading.place(x=298, y=114)

settings_bottom_heading = Label(
    settings_frame,
    text="Selection",
    font=("Hitchcut", 42),
    bg="#FFF1E1"
)
settings_bottom_heading.place(x=266, y=156)

settings_top_heading.tkraise()

# This container groups the four maths operations available in the quiz: addition,
# subtraction, multiplication, and division. The player can select the operations they
# would like to practise.
operations_container = Label(
    settings_frame,
    image=settings_container_img,
    bg="#85BB59",
    borderwidth=0
)
operations_container.place(x=54, y=276)

operations_container_heading = Label(
    settings_frame,
    text="Operations",
    font=("Hitchcut", 24),
    bg="#FFF1E1"
)
operations_container_heading.place(x=130, y=316)

addition_check = Checkbutton(
    settings_frame,
    text="Addition (+)",
    font=("Tallow Sans TC", 16, "bold"),
    activebackground="#FFF1E1",
    bg="#FFF1E1",
    justify="center",
    variable=addition_var
)
addition_check.place(x=80, y=390, width=140)

subtraction_check = Checkbutton(
    settings_frame,
    text="Subtract (-)",
    font=("Tallow Sans TC", 16, "bold"),
    activebackground="#FFF1E1",
    bg="#FFF1E1",
    justify="center",
    variable=subtraction_var
)
subtraction_check.place(x=80, y=440, width=140)

multiplication_check = Checkbutton(
    settings_frame,
    text="Multiply (×)",
    font=("Tallow Sans TC", 16, "bold"),
    activebackground="#FFF1E1",
    bg="#FFF1E1",
    justify="center",
    variable=multiplication_var
)
multiplication_check.place(x=224, y=390, width=140)

division_check = Checkbutton(
    settings_frame,
    text="Division (÷)",
    font=("Tallow Sans TC", 16, "bold"),
    activebackground="#FFF1E1",
    bg="#FFF1E1",
    justify="center",
    variable=division_var
)
division_check.place(x=224, y=440, width=140)

options_container = Label(
    settings_frame,
    image=settings_container_img,
    bg="#85BB59",
    borderwidth=0
)
options_container.place(x=414, y=276)

options_container_heading = Label(
    settings_frame,
    text="Options",
    font=("Hitchcut", 24),
    bg="#FFF1E1"
)
options_container_heading.place(x=516, y=316)

# These settings control the optional timer and hint features. The checkboxes allow the
# player to enable or disable each feature, while the spinboxes let them choose the timer
# duration and the number of hints available.
timer_check = Checkbutton(
    settings_frame,
    text="Enable Timer",
    font=("Tallow Sans TC", 16, "bold"),
    activebackground="#FFF1E1",
    bg="#FFF1E1",
    justify="center",
    variable=timer_var
)
timer_check.place(x=440, y=390, width=140)

timer_instruction = Label(
    settings_frame,
    text="10-120 Seconds",
    font=("Roboto", 9, "bold"),
    bg="#FFF1E1"
)
timer_instruction.place(x=440, y=420, width=140)

timer_spinbox = Spinbox(
    settings_frame,
    font=("Roboto", 12),
    from_=10,
    to=120,
    increment=5,
    justify="center"
)
timer_spinbox.place(x=460, y=446, width=100)

hint_check = Checkbutton(
    settings_frame,
    text="Enable Hints",
    font=("Tallow Sans TC", 16, "bold"),
    activebackground="#FFF1E1",
    bg="#FFF1E1",
    justify="center",
    variable=hint_var
)
hint_check.place(x=586, y=390, width=140)

hint_instruction = Label(
    settings_frame,
    text="1-10 Hints",
    font=("Roboto", 9, "bold"),
    bg="#FFF1E1"
)
hint_instruction.place(x=586, y=420, width=140)

hint_spinbox = Spinbox(
    settings_frame,
    font=("Roboto", 12),
    from_=1,
    to=10,
    increment=1,
    justify="center"
)
hint_spinbox.place(x=606, y=446, width=100)

# These navigation buttons let the player continue to choose a tree or return to the
# difficulty screen to change the selected level.
settings_next_button = Button(
    settings_frame,
    image=next_button_img,
    activebackground="#6CA4B5",
    bg="#6CA4B5",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=display_tree
)
settings_next_button.place(x=694, y=36)

settings_back_button = Button(
    settings_frame,
    image=back_button_img,
    activebackground="#85BB59",
    bg="#85BB59",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=display_difficulty
)
settings_back_button.place(x=54, y=36)

# ----------------------------
#         TREE FRAME
# ----------------------------
# This screen presents the three tree types available in the game: apple, avocado, and
# orange. The player can choose which tree they would like to grow while completing the quiz.
tree_frame = Frame(root)
tree_frame.place(x=0, y=0, width=800, height=600)

background_v3_img3 = ImageTk.PhotoImage(bg_v33)
tree_background = Label(tree_frame, image=background_v3_img3)
tree_background.place(x=0, y=0, relwidth=1, relheight=1)

tree_top_heading = Label(
    tree_frame,
    text="Tree",
    font=("Hitchcut", 34),
    bg="#FFF1E1"
)
tree_top_heading.place(x=344, y=114)

tree_bottom_heading = Label(
    tree_frame,
    text="Selection",
    font=("Hitchcut", 42),
    bg="#FFF1E1"
)
tree_bottom_heading.place(x=266, y=156)

tree_top_heading.tkraise()

# These tree selection buttons display the available tree images, with a caption underneath
# each one to identify the tree type. The player can select the tree they want to grow.
apple_tree = Button(
    tree_frame,
    image=apple_img,
    activebackground="#85BB59",
    bg="#85BB59",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=lambda: select_tree("Apple")
)
apple_tree.place(x=54, y=276)

apple_tree_label = Label(
    tree_frame,
    text="Apple Tree",
    font=("Tallow Sans TC", 18, "bold"),
    bg="#FFF1E1"
)
apple_tree_label.place(x=126, y=460)

avocado_tree = Button(
    tree_frame,
    image=avocado_img,
    activebackground="#85BB59",
    bg="#85BB59",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=lambda: select_tree("Avocado")
)
avocado_tree.place(x=290, y=276)

avocado_tree_label = Label(
    tree_frame,
    text="Avocado Tree",
    font=("Tallow Sans TC", 18, "bold"),
    bg="#FFF1E1"
)
avocado_tree_label.place(x=350, y=460)

orange_tree = Button(
    tree_frame,
    image=orange_img,
    activebackground="#85BB59",
    bg="#85BB59",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=lambda: select_tree("Orange")
)
orange_tree.place(x=526, y=276)

orange_tree_label = Label(
    tree_frame,
    text="Orange Tree",
    font=("Tallow Sans TC", 18, "bold"),
    bg="#FFF1E1"
)
orange_tree_label.place(x=594, y=460)

# These navigation buttons let the player begin the quiz with their chosen tree or return
# to the settings screen to adjust the quiz options.
tree_next_button = Button(
    tree_frame,
    image=next_button_img,
    activebackground="#6CA4B5",
    bg="#6CA4B5",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=confirm_start_quiz
)
tree_next_button.place(x=694, y=36)

tree_back_button = Button(
    tree_frame,
    image=back_button_img,
    activebackground="#85BB59",
    bg="#85BB59",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=display_settings
)
tree_back_button.place(x=54, y=36)

# ----------------------------
#         QUIZ FRAME
# ----------------------------
# This is the main gameplay screen where the player answers the maths questions. It also
# displays the current question number, answer entry box, feedback, quiz information, and
# the selected tree so the player can follow their progress.
quiz_frame = Frame(root)
quiz_frame.place(x=0, y=0, width=800, height=600)

background_v4_img = ImageTk.PhotoImage(bg_v4)
quiz_background = Label(quiz_frame, image=background_v4_img)
quiz_background.place(x=0, y=0, relwidth=1, relheight=1)

# These labels identify the quiz screen and show which question the player is answering,
# as well as the maths problem they need to solve.
quiz_heading = Label(
    quiz_frame,
    text="Math Quiz",
    font=("Hitchcut", 42),
    bg="#FFF1E1"
)
quiz_heading.place(x=388, y=122)

question_counter = Label(
    quiz_frame,
    text="Question 1",
    font=("Tallow Sans TC", 28, "bold"),
    bg="#FFF1E1",
    justify="center"
)
question_counter.place(x=420, y=230, width=240)

question_label = Label(
    quiz_frame,
    text="2110+9210=?",
    font=("Roboto", 18),
    bg="#FFF1E1",
    justify="center"
)
question_label.place(x=420, y=276, width=240)

# This entry box is where the player types their answer to the current maths question
# before submitting it for checking.
answer_entry = Entry(
    quiz_frame,
    font=("Roboto", 16),
    width=18,
    justify="center"
)
answer_entry.place(x=400, y=326, width=280)

# This label is used to display feedback after an answer is submitted, such as whether
# the response is correct or whether the player should try again.
feedback_label = Label(
    quiz_frame,
    text="Incorrect! Try Again!",
    font=("Roboto", 10),
    bg="#FFF1E1",
    justify="center"
)
feedback_label.place(x=410, y=366, width=280)

# The status area groups together the information the player may need to check
# throughout the quiz, including time, score, tree type, and growth stage.
quiz_status = Label(
    quiz_frame,
    text="Quiz Status",
    font=("Hitchcut", 20),
    bg="#FFF1E1"
)
quiz_status.place(x=84, y=122)

quiz_time_label = Label(
    quiz_frame,
    text="Time\n120",
    font=("Roboto", 8, "bold"),
    bg="#FFF1E1",
    justify="center"
)
quiz_time_label.place(x=116, y=180, width=50)

quiz_score_label = Label(
    quiz_frame,
    text="Score\n100",
    font=("Roboto", 8, "bold"),
    bg="#FFF1E1",
    justify="center"
)
quiz_score_label.place(x=204, y=180, width=50)

quiz_fruit_label = Label(
    quiz_frame,
    text="Fruit\nApple",
    font=("Roboto", 8, "bold"),
    bg="#FFF1E1",
    justify="center"
)
quiz_fruit_label.place(x=116, y=214, width=50)

quiz_growth_label = Label(
    quiz_frame,
    text="Growth\nSeed",
    font=("Roboto", 8, "bold"),
    bg="#FFF1E1",
    justify="center"
)
quiz_growth_label.place(x=204, y=214, width=50)

# This image displays the player's selected tree during the quiz. It can be updated to
# show the tree's current growth stage as the player earns progress.
quiz_tree_status = Label(
    quiz_frame,
    image=seed_img,
    bg="#FFF1E1",
    justify="center",
    width=170,
    height=210
)
quiz_tree_status.place(x=80, y=260)

# These buttons provide the main quiz controls. The player can pause the game, request
# a hint if hints are enabled, or submit their answer to be checked.
quiz_back_button = Button(
    quiz_frame,
    image=back_button_img,
    activebackground="#85BB59",
    bg="#85BB59",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=leave_quiz
)
quiz_back_button.place(x=54, y=36)

pause_button = Button(
    quiz_frame,
    image=button_v3,
    text="Pause",
    font=("Tallow Sans TC", 16, "bold"),
    activebackground="#85BB59",
    bg="#85BB59",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=toggle_pause
)
pause_button.place(x=330, y=456)

hint_button = Button(
    quiz_frame,
    image=button_v3,
    text="Hint",
    font=("Tallow Sans TC", 16, "bold"),
    activebackground="#85BB59",
    bg="#85BB59",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=give_hint
)
hint_button.place(x=666, y=456)

submit_button = Button(
    quiz_frame,
    image=button_v2,
    text="Submit",
    font=("Tallow Sans TC", 16, "bold"),
    activebackground="#85BB59",
    bg="#85BB59",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=check_answer
)
submit_button.place(x=450, y=456)

# ----------------------------
#        RESULTS FRAME
# ----------------------------
# This screen presents the player's results after the quiz is completed. It displays the
# final score, grade, feedback message, and the growth stage reached by the chosen tree.
results_frame = Frame(root)
results_frame.place(x=0, y=0, width=800, height=600)

background_v5_img = ImageTk.PhotoImage(bg_v5)
results_background = Label(results_frame, image=background_v5_img)
results_background.place(x=0, y=0, relwidth=1, relheight=1)

# These labels summarise the player's performance by showing the results heading, final
# score, grade, and a short feedback message based on how they did in the quiz.
results_heading = Label(
    results_frame,
    text="Quiz Results",
    font=("Hitchcut", 36),
    bg="#FFF1E1"
)
results_heading.place(x=380, y=138)

results_score_label = Label(
    results_frame,
    text="Score: 100",
    font=("Tallow Sans TC", 28, "bold"),
    bg="#FFF1E1",
    justify="center"
)
results_score_label.place(x=426, y=230, width=240)

results_grade_label = Label(
    results_frame,
    text="Grade: A",
    font=("Tallow Sans TC", 28, "bold"),
    bg="#FFF1E1",
    justify="center"
)
results_grade_label.place(x=426, y=270, width=240)

results_comment_label = Label(
    results_frame,
    text="Comment: Amazing Work! Keep up\nthis streak.",
    font=("Roboto", 12),
    bg="#FFF1E1",
    justify="center"
)
results_comment_label.place(x=378, y=324, width=320, height=60)

# This section mirrors the tree information from the quiz screen so the player can
# see the tree type and final growth stage alongside their quiz results.
results_tree_status_heading = Label(
    results_frame,
    text="Tree Status",
    font=("Hitchcut", 20),
    bg="#FFF1E1"
)
results_tree_status_heading.place(x=84, y=122)

results_fruit_label = Label(
    results_frame,
    text="Fruit\nApple",
    font=("Roboto", 8, "bold"),
    bg="#FFF1E1",
    justify="center"
)
results_fruit_label.place(x=116, y=180, width=50)

results_growth_label = Label(
    results_frame,
    text="Growth\nSeed",
    font=("Roboto", 8, "bold"),
    bg="#FFF1E1",
    justify="center"
)
results_growth_label.place(x=204, y=180, width=50)

results_tree_image = Label(
    results_frame,
    image=seed_img,
    bg="#FFF1E1",
    justify="center",
    width=170,
    height=210
)
results_tree_image.place(x=80, y=260)

# These buttons allow the player to start another round from the difficulty selection
# screen or quit Bloom Quest and close the application.
results_replay_button = Button(
    results_frame,
    image=button_v2,
    text="Replay",
    font=("Tallow Sans TC", 16, "bold"),
    activebackground="#80B159",
    bg="#80B159",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=replay_quiz
)
results_replay_button.place(x=330, y=456)

results_quit_button = Button(
    results_frame,
    image=button_v2,
    text="Quit",
    font=("Tallow Sans TC", 16, "bold"),
    activebackground="#80B159",
    bg="#80B159",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=root.destroy
)
results_quit_button.place(x=570, y=456)

# No difficulty or tree is preselected; the player must make both choices.
update_quiz_status()
update_tree_growth()
display_menu()
root.mainloop()