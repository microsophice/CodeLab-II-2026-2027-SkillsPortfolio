from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import os, random

# ----------------------------
#         FILE PATHS
# ----------------------------
background_path_1 = os.path.join(os.path.dirname(__file__),
                               "Images",
                               "MQ-Background-V1.png"
)

background_path_2 = os.path.join(os.path.dirname(__file__),
                                 "Images",
                                 "MQ-Background-V2.png"
)

button_path = os.path.join(os.path.dirname(__file__),
                              "Images",
                              "MQ-Menu-Button.png"
)

mechanics_math_path = os.path.join(os.path.dirname(__file__),
                              "Images",
                              "MQ-Mechanics-Math.png"
)

mechanics_coin_path = os.path.join(os.path.dirname(__file__),
                              "Images",
                              "MQ-Mechanics-Coin.png"
)

mechanics_tree_path = os.path.join(os.path.dirname(__file__),
                              "Images",
                              "MQ-Mechanics-Tree.png"
)

next_button_path = os.path.join(os.path.dirname(__file__),
                              "Images",
                              "MQ-Next-Button.png"
)

back_button_path = os.path.join(os.path.dirname(__file__),
                              "Images",
                              "MQ-Back-Button.png"
)

# ----------------------------
#       FRAME FUNCTIONS
# ----------------------------
def switch_to_frame(frame, page_name):
    global current_page
    current_page = page_name
    frame.tkraise()

def display_menu():
    switch_to_frame(menu_frame, "menu")

def display_mechanics():
    switch_to_frame(mechanics_frame, "mechanics")

bg_1 = Image.open(background_path_1)
bg_1 = bg_1.resize((800, 600), Image.Resampling.LANCZOS)

bg_2 = Image.open(background_path_2)
bg_2 = bg_2.resize((800, 600), Image.Resampling.LANCZOS)

# ----------------------------
#         MAIN WINDOW
# ----------------------------
root = Tk()
root.title("Exercise 1: Math Quiz")
root.geometry("800x600")
root.resizable(False, False)

# ----------------------------
#         MENU FRAME
# ----------------------------
menu_frame = Frame(root)
menu_frame.place(x=0, y=0, width=800, height=600)

background_img_1 = ImageTk.PhotoImage(bg_1)
menu_background = Label(menu_frame, image=background_img_1)
menu_background.place(x=0, y=0, relwidth=1, relheight=1)

button_img = ImageTk.PhotoImage(Image.open(button_path).resize((210, 46)))

menu_top_heading = Label(
    menu_frame,
    text="Embark on the",
    font=("Hitchcut", 22),
    bg="#FFF1E1"
)
menu_top_heading.place(x=284, y=132)

menu_middle_heading = Label(
    menu_frame,
    text="Bloom Quest",
    font=("Hitchcut", 30),
    bg="#FFF1E1"
)
menu_middle_heading.place(x=266, y=158)

menu_bottom_heading = Label(
    menu_frame,
    text="Solve Equations. Plant Trees.",
    font=("Tallow Sans TC", 18, "bold"),
    bg="#FFF1E1"
)
menu_bottom_heading.place(x=294, y=230)

menu_top_heading.tkraise()

menu_play_button = Button(
    menu_frame,
    image=button_img,
    text="Play",
    font=("Tallow Sans TC", 16, "bold"),
    activebackground="#31465B",
    bg="#31465B",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=display_mechanics
)
menu_play_button.place(x=292, y=350, width=210, height=46,)

menu_quit_button = Button(
    menu_frame,
    image=button_img,
    text="Quit",
    font=("Tallow Sans TC", 16, "bold"),
    activebackground="#80B159",
    bg="#80B159",
    compound="center",
    borderwidth=0,
    cursor="hand2",
    command=root.destroy
)
menu_quit_button.place(x=292, y=420, width=210, height=46,)

# ----------------------------
#       MECHANICS FRAME
# ----------------------------
mechanics_frame = Frame(root)
mechanics_frame.place(x=0, y=0, width=800, height=600)

background_img_2 = ImageTk.PhotoImage(bg_2)
mechanics_background = Label(mechanics_frame, image=background_img_2)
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

mechanics_explanation = Label(
    mechanics_frame,
    text=("The goal of this quest is to grow a tree by solving math questions. \nYou will be given the option "
          "to pick your difficulty level, math\n operations, settings such as timers and hints, and your chosen tree. "
          "\nThe quiz contains 10 questions. Correct answers reward you with \ncoins that are spent on items that nurture "
          "your tree from a small \nsapling into a thriving plant!"),
    font=("Tallow Sans TC", 12, "bold"),
    bg="#FFF1E1",
    justify="left"
)
mechanics_explanation.place(x=370, y=110)

math_img = ImageTk.PhotoImage(
    Image.open(mechanics_math_path).resize((220, 260))
)

coin_img = ImageTk.PhotoImage(
    Image.open(mechanics_coin_path).resize((220, 260))
)

tree_img = ImageTk.PhotoImage(
    Image.open(mechanics_tree_path).resize((220, 260))
)

mechanics_math = Label(
    mechanics_frame,
    image=math_img,
    bg="#85BB59",
    borderwidth=0
)
mechanics_math.place(x=54, y=280)

mechanics_math_text = Label(
    mechanics_frame,
    text="Solve Math",
    font=("Tallow Sans TC", 18, "bold"),
    bg="#FFF1E1"
)
mechanics_math_text.place(x=120, y=480)

mechanics_coin = Label(
    mechanics_frame,
    image=coin_img,
    bg="#85BB59",
    borderwidth=0
)
mechanics_coin.place(x=290, y=280)

mechanics_coin_text = Label(
    mechanics_frame,
    text="Earn Coin",
    font=("Tallow Sans TC", 18, "bold"),
    bg="#FFF1E1"
)
mechanics_coin_text.place(x=366, y=480)

mechanics_tree = Label(
    mechanics_frame,
    image=tree_img,
    bg="#85BB59",
    borderwidth=0
)
mechanics_tree.place( x=526, y=280)

mechanics_tree_text = Label(
    mechanics_frame,
    text="Earn Coin",
    font=("Tallow Sans TC", 18, "bold"),
    bg="#FFF1E1"
)
mechanics_tree_text.place(x=602, y=480)

next_button_img = ImageTk.PhotoImage(
    Image.open(next_button_path).resize((50, 36))
)

back_button_img = ImageTk.PhotoImage(
    Image.open(back_button_path).resize((50, 36))
)

mechanics_next_button = Button(
    mechanics_frame,
    image=next_button_img,
    activebackground="#6CA4B5",
    bg="#6CA4B5",
    compound="center",
    borderwidth=0,
    cursor="hand2"
)
mechanics_next_button.place(x=694, y=40)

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
mechanics_back_button.place(x=54, y=40)

# ----------------------------
#      DIFFICULTY FRAME
# ----------------------------
difficulty_frame = Frame(root)
difficulty_frame.place(x=0, y=0, width=800, height=600)



display_menu()
root.mainloop()