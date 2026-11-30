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

# These are the difficulty buttons, allowing users to pick from easy, moderate, or advanced, showing
# the number of digits used in each difficulty level. The descriptions underneath explain the
# number range that the player can expect when answering questions.
# The three difficulty cards use the same background image, with separate headings and
# descriptions to distinguish the Easy, Moderate, and Advanced number ranges.
easy_button = Button(
    difficulty_frame,
    image=difficulty_button_img,
    activebackground="#85BB59",
    bg="#85BB59",
    compound="center",
    borderwidth=0,
    cursor="hand2"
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
    cursor="hand2"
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
    cursor="hand2"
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
    command=display_settings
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
# The two containers separate the quiz customisation options into maths operations
# on the left and optional gameplay features on the right.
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
    justify="center"
)
addition_check.place(x=80, y=390, width=140)

subtraction_check = Checkbutton(
    settings_frame,
    text="Subtract (-)",
    font=("Tallow Sans TC", 16, "bold"),
    activebackground="#FFF1E1",
    bg="#FFF1E1",
    justify="center"
)
subtraction_check.place(x=80, y=440, width=140)

multiplication_check = Checkbutton(
    settings_frame,
    text="Multiply (×)",
    font=("Tallow Sans TC", 16, "bold"),
    activebackground="#FFF1E1",
    bg="#FFF1E1",
    justify="center"
)
multiplication_check.place(x=224, y=390, width=140)

division_check = Checkbutton(
    settings_frame,
    text="Division (÷)",
    font=("Tallow Sans TC", 16, "bold"),
    activebackground="#FFF1E1",
    bg="#FFF1E1",
    justify="center"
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
    justify="center"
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
    justify="center"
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
# Each tree option is displayed as a large image button so the player can identify
# and choose their preferred tree before the quiz starts.
apple_tree = Button(
    tree_frame,
    image=apple_img,
    activebackground="#85BB59",
    bg="#85BB59",
    compound="center",
    borderwidth=0,
    cursor="hand2"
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
    cursor="hand2"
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
    cursor="hand2"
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
    command=display_quiz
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
    bg="#FFF1E1"
)
question_counter.place(x=486, y=230)

question_label = Label(
    quiz_frame,
    text="2110 + 9210 = ?",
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
    font=("Roboto", 12),
    bg="#FFF1E1",
    justify="center"
)
feedback_label.place(x=420, y=366, width=240)

# These labels provide a quick overview of the player's quiz progress. They display the
# remaining time, current score, selected fruit or tree type, and the tree's current growth stage.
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
pause_button = Button(
    quiz_frame,
    image=button_v3,
    text="Pause",
    font=("Tallow Sans TC", 16, "bold"),
    activebackground="#85BB59",
    bg="#85BB59",
    compound="center",
    borderwidth=0,
    cursor="hand2"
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
    cursor="hand2"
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
    command=display_results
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


# These labels show which tree the player selected and the growth stage it reached by
# the end of the quiz, giving a visual summary of their progress.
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

tree_status = Label(
    quiz_frame,
    image=seed_img,
    bg="#FFF1E1",
    justify="center",
    width=170,
    height=210
)
tree_status.place(x=80, y=260)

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
    command=display_difficulty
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


display_menu()
root.mainloop()