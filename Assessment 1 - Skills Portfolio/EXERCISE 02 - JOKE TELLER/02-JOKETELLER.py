from tkinter import *
from PIL import Image, ImageTk
import json
import os
import random

# ----------------------------
#    DATA LOADING / SAVING
# ----------------------------

# This function loads all jokes from the JSON file and returns the list under "Joke List".
def load_jokes(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)
    return data.get("Joke List", [])

# This function reads saved favorite jokes from disk, returning an empty list if the file is missing or invalid.
def load_favorites(fav_path):
    if not os.path.exists(fav_path):
        return []
    try:
        with open(fav_path, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data.get("Favorites", [])
    except (json.JSONDecodeError, OSError):
        return []

# This function writes the current list of favorite jokes to the favorites JSON file.
def save_favorites(fav_path, fav_list):
    with open(fav_path, "w", encoding="utf-8") as file:
        json.dump({"Favorites": fav_list}, file, indent=4)

# ----------------------------
#    JOKE & FAVORITE LOGIC
# ----------------------------
# This function filters available jokes by the chosen genre or returns all jokes when "All" is selected.
def get_filtered_jokes():
    selected = selected_genre.get()
    if selected == "All":
        return jokes
    return [j for j in jokes if j.get("Genre") == selected]

# This function checks whether a given joke already exists inside the saved favorites list.
def is_favorited(joke):
    if not joke:
        return False
    return any(
        f.get("Joke") == joke.get("Joke") and f.get("Punchline") == joke.get("Punchline")
        for f in favorites
    )

# This function updates the favorite button text and color based on whether the active joke is favorited.
def update_favorite_button_visual():
    if current_joke and is_favorited(current_joke):
        favorite_button.config(text="♥ Favorited", fg="#c92a2a")
    else:
        favorite_button.config(text="♡ Favorite", fg="#111111")

# This function picks a random joke from the active genre pool, shows its setup, and locks favorite until revealed.
def tell_joke():
    global current_joke, punchline_revealed
    pool = get_filtered_jokes()
    if not pool:
        joke_label.config(text="No jokes found for this genre.")
        punchline_button.config(state=DISABLED)
        favorite_button.config(state=DISABLED)
        return

    current_joke = random.choice(pool)
    punchline_revealed = False
    joke_label.config(text=current_joke["Joke"])
    punchline_button.config(state=NORMAL)
    favorite_button.config(state=DISABLED)
    update_favorite_button_visual()

# This function updates the primary joke button label to "Next Joke" after a joke is shown.
def change_joke_text():
    joke_button.config(text="Next Joke")

# This function reveals the punchline below the setup and enables the favorite button for the current joke.
def reveal_punchline():
    global punchline_revealed
    if not current_joke:
        return
    punchline_revealed = True
    joke_label.config(
        text=f"{current_joke['Joke']}\n\n{current_joke['Punchline']}"
    )
    punchline_button.config(state=DISABLED)

    favorite_button.config(state=NORMAL)
    update_favorite_button_visual()

# This function adds or removes the current joke in favorites, saves to disk, and refreshes the counter label.
def toggle_favorite():
    if not current_joke or not punchline_revealed:
        return

    if is_favorited(current_joke):
        favorites[:] = [
            f for f in favorites
            if not (
                f.get("Joke") == current_joke.get("Joke")
                and f.get("Punchline") == current_joke.get("Punchline")
            )
        ]
    else:
        favorites.append(current_joke)

    save_favorites(favorites_path, favorites)
    update_favorite_button_visual()
    fav_count_label.config(text=f"Favorites: {len(favorites)}")

# ----------------------------
#      FILE PATH & DATA
# ----------------------------
# These paths point to the joke JSON files, background image, and button graphic relative to this script.
base_dir = os.path.dirname(__file__)
json_path = os.path.join(base_dir, "RandomJokes.json")
favorites_path = os.path.join(base_dir, "FavoriteJokes.json")
icon_path = os.path.join(base_dir, "IMAGES", "TentIcon.ico")
background_path = os.path.join(base_dir, "IMAGES", "Background.png")
button_path = os.path.join(base_dir, "IMAGES", "Button.png")

# This loads jokes and saved favorites, initializes state variables, and builds the genre dropdown options.
jokes = load_jokes(json_path)
favorites = load_favorites(favorites_path)
current_joke = None
punchline_revealed = False

genres = ["All"] + sorted(
    {j.get("Genre", "General") for j in jokes if j.get("Genre")}
)

# ----------------------------
#         MAIN WINDOW
# ----------------------------
root = Tk()
root.title("Exercise 2: Joke Teller")
root.geometry("500x700")
root.resizable(False, False)

root.iconbitmap(icon_path)

# This loads, resizes, and places the background image across the entire window.
bg = Image.open(background_path)
bg = bg.resize((500, 700), Image.Resampling.LANCZOS)
background_img = ImageTk.PhotoImage(bg)

background = Label(root, image=background_img)
background.place(x=0, y=0, relwidth=1, relheight=1)
background.image = background_img

# This prepares standard and compact button images for the GUI controls.
button_img = ImageTk.PhotoImage(Image.open(button_path).resize((210, 36)))
small_button_img = ImageTk.PhotoImage(Image.open(button_path).resize((100, 34)))

# These labels render the title headings at the top of the screen.
welcome_heading = Label(
    root,
    text="Welcome to",
    font=("CCMrMamoulianBlather W00 Rg", 26),
    bg="#ffffff",
    bd=0
)
welcome_heading.pack(pady=(110, 0))

main_heading = Label(
    root,
    text="Joke Teller",
    font=("CCMrMamoulianBlather W00 Rg", 34),
    bg="#ffffff",
    bd=0
)
main_heading.pack(pady=0)

# This container holds the genre selector label and dropdown menu.
genre_frame = Frame(root, bg="#ffffff")
genre_frame.pack(pady=(8, 4))

Label(
    genre_frame,
    text="Genre:",
    font=("Roboto", 10, "bold"),
    bg="#ffffff"
).pack(side="left", padx=(6, 4), pady=(10, 6))

selected_genre = StringVar(root)
selected_genre.set(genres[0])

genre_menu = OptionMenu(genre_frame, selected_genre, *genres)
genre_menu.config(font=("Roboto", 10), bg="#f8f9fa", relief=FLAT, highlightthickness=1)
genre_menu.pack(side="left", padx=(0, 6), pady=(10, 6))

# This label displays how many jokes are currently saved in favorites.
fav_count_label = Label(
    root,
    text=f"Favorites: {len(favorites)}",
    font=("Roboto", 10, "bold"),
    bg="#ffffff",
    fg="#c92a2a",
    cursor="hand2"
)
fav_count_label.pack(pady=(6, 10))

# This label displays the active joke setup, punchline, or status prompt.
joke_label = Label(
    root,
    text="Pick a Genre and Click 'Tell Joke'!",
    font=("Roboto", 12),
    bg="white",
    wraplength=350,
    justify="center"
)
joke_label.pack(ipady=8, ipadx=8, pady=(6, 12))

# These buttons tell or advance jokes, reveal punchlines, favorite the current joke, and quit the app.
joke_button = Button(
    root,
    text="Tell Joke",
    image=button_img,
    font=("Roboto", 11, "bold"),
    compound="center",
    cursor="hand2",
    command=lambda: [tell_joke(), change_joke_text()]
)
joke_button.place(x=145, y=450, height=36, width=210)

punchline_button = Button(
    root,
    text="Show Punchline",
    image=button_img,
    font=("Roboto", 11, "bold"),
    compound="center",
    state=DISABLED,
    cursor="hand2",
    command=reveal_punchline
)
punchline_button.place(x=145, y=496, height=36, width=210)

favorite_button = Button(
    root,
    text="♡ Favorite",
    image=small_button_img,
    font=("Roboto", 10, "bold"),
    compound="center",
    state=DISABLED,
    cursor="hand2",
    command=toggle_favorite
)
favorite_button.place(x=145, y=542, height=34, width=100)

quit_button = Button(
    root,
    text="Quit",
    image=small_button_img,
    font=("CCMrMamoulianBlather W00 Rg", 13),
    fg="#9c454a",
    compound="center",
    cursor="hand2",
    command=root.destroy
)
quit_button.place(x=255, y=542, height=34, width=100)

# This starts the Tkinter event loop.
root.mainloop()