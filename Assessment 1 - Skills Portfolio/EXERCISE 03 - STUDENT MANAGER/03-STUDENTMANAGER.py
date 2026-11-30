from tkinter import *
from tkinter import messagebox, simpledialog
from tkinter.ttk import Style, Treeview, Combobox
import json, os

# This constraint builds the full path to StudentMarks.json inside the same folder as this script.
base_dir = os.path.dirname(os.path.abspath(__file__))
data_file = os.path.join(base_dir, "StudentMarks.json")
icon_path = os.path.join(base_dir, "BookIcon.ico")

# ----------------------------
#       APP CONSTRAINTS
# ----------------------------
# These constraints contain the core application settings used throughout the Student Manager.
# They define the location of the data file, application, university details, class information,
# instructor credentials, security settings like login attempts and lockout duration, and the max
# marks available for coursework and exams.
university_name = "Ivy University"
app_title = "Student Manager"
default_class_name = "Computer Science 101"
instructor_username = "instructor"
instructor_password = "ivy123"
max_login_attempts = 3
lockout_seconds = 30
coursework_max = 20
exam_max = 100


# These color constraints control the visual appearance of the user interface. They are used to
# provide a consistent design across buttons, backgrounds, text, cards, warnings, and error messages.
color_primary = "#7B528E"
color_primary_hover = "#5E3D6E"
color_accent = "#9C72B0"
color_background = "#F4F1E8"
color_card = "#FFFFFF"
color_text = "#222222"
color_muted = "#666666"
color_error = "#B00020"
color_danger = "#A61C1C"

# ----------------------------
#    DATA LOADING / SAVING
# ----------------------------
# This function converts one student record into a clean dictionary format and
# keeps older coursework keys working alongside newer coursework lists.

def format_student_record(raw_student):
    if "Coursework_Marks" in raw_student:
        coursework_marks = list(raw_student["Coursework_Marks"])
    else:
        coursework_marks = [
            value for key, value in raw_student.items()
            if key.startswith("Coursework_Mark_")
        ]

    raw_attendance = raw_student.get("Attendance", 100)
    if isinstance(raw_attendance, float) and 0.0 <= raw_attendance <= 1.0:
        attendance = int(round(raw_attendance * 100))
    else:
        attendance = int(round(float(raw_attendance)))

    return {
        "Student_ID": int(raw_student["Student_ID"]),
        "Student_Name": raw_student["Student_Name"],
        "Attendance": raw_student.get("Attendance", 100),
        "Coursework_Marks": coursework_marks,
        "Exam_Mark": raw_student["Exam_Mark"],
    }

# This function loads student data whether the JSON file is a list, a Student Records dict, or a Classes dict.
def load_data():
    try:
        with open(data_file, "r", encoding="utf-8") as file:
            raw_data = json.load(file)
    except (json.JSONDecodeError, OSError):
        messagebox.showerror("Load Error", f"Could not read {data_file}. Starting with empty data.")
        return {"Classes": {default_class_name: []}}

    if isinstance(raw_data, list):
        raw_data = {"Classes": {default_class_name: raw_data}}
    elif isinstance(raw_data, dict) and "Classes" not in raw_data:
        raw_data = {"Classes": {default_class_name: raw_data.get("Student Records", [])}}
    elif not isinstance(raw_data, dict):
        messagebox.showerror("Load Error", f"Unexpected format in {data_file}. Starting with empty data.")
        return {"Classes": {default_class_name: []}}

    for class_name, students in raw_data["Classes"].items():
        raw_data["Classes"][class_name] = [format_student_record(s) for s in students]
    return raw_data

# This function writes all classes and students back to the JSON file after any change.
def save_data(data):
    try:
        with open(data_file, "w") as file:
            json.dump(data, file, indent=4)
    except OSError:
        messagebox.showerror("Save Error", f"Could not write to {data_file}.")

# ----------------------------
#      MARK CALCULATIONS
# ----------------------------

# This function adds up all coursework scores for one student.
def calculate_coursework_total(student):
    return sum(student["Coursework_Marks"])

# This function finds the maximum marks available for a student's coursework and exam.
def calculate_max_marks(student):
    return coursework_max * len(student["Coursework_Marks"]) + exam_max

# This function calculates a student's overall percentage score.
def calculate_overall_percentage(student):
    total_available = calculate_max_marks(student)
    if total_available == 0:
        return 0.0
    return (calculate_coursework_total(student) + student["Exam_Mark"]) / total_available * 100

# This function turns a percentage into a letter grade from A to F.
def get_letter_grade(percentage):
    if percentage >= 70:
        return "A"
    if percentage >= 60:
        return "B"
    if percentage >= 50:
        return "C"
    if percentage >= 40:
        return "D"
    return "F"

# This function calculates the average percentage across all students in a class.
def calculate_class_average(students):
    if not students:
        return 0.0
    return sum(calculate_overall_percentage(s) for s in students) / len(students)

# ----------------------------
#      INPUT VALIDATION
# ----------------------------
# This function checks that an entered value is a whole number within the allowed range.

def validate_number_input(text, label, minimum, maximum):
    try:
        value = int(text.strip())
    except ValueError:
        raise ValueError(f"{label} must be a whole number.")
    if not minimum <= value <= maximum:
        raise ValueError(f"{label} must be between {minimum} and {maximum}.")
    return value

# ----------------------------
#        SORT OPTIONS
# ----------------------------
# This dictionary connects each sort choice to the student field used when sorting.

sort_options = {
    "Student ID": lambda s: s["Student_ID"],
    "Name": lambda s: s["Student_Name"].lower(),
    "Attendance": lambda s: s["Attendance"],
    "Coursework Total": calculate_coursework_total,
    "Exam Mark": lambda s: s["Exam_Mark"],
    "Overall %": calculate_overall_percentage
}

# ----------------------------
#  ADD / UPDATE STUDENT FORM
# ----------------------------
# This class creates a pop-up window used to add a new student or update an existing one.

class StudentFormDialog(Toplevel):
    def __init__(self, parent, existing_ids, student=None):
        super().__init__(parent)
        self.title("Update Student Details" if student else "Add New Student")
        self.configure(bg=color_background)
        self.resizable(False, False)
        self.iconbitmap(icon_path)
        self.transient(parent)
        self.grab_set()

        self.existing_ids = existing_ids
        self.student = student
        self.result = None
        self.coursework_marks = list(student["Coursework_Marks"]) if student else [0, 0, 0]

        banner = Frame(
            self,
            bg=color_primary,
            padx=18,
            pady=12,
        )
        banner.pack(fill="x")

        banner_title = Label(
            banner,
            text="Update Student Record" if student else "Register New Student",
            font=("Georgia", 14, "bold"),
            fg="white",
            bg=color_primary,
        )
        banner_title.pack(anchor="w")

        form = Frame(
            self,
            bg=color_background,
            padx=20,
            pady=15,
        )
        form.pack(fill="both")

        # These fields let the instructor enter student ID, name, attendance, and exam score.
        self.entries = {}
        fields = [
            ("id", "Student ID (1000-9999):"),
            ("name", "Full Student Name:"),
            ("attendance", "Attendance % (0-100):"),
            ("exam", f"Final Exam Mark (0-{exam_max}):"),
        ]
        for row, (key, label_text) in enumerate(fields):
            field_label = Label(
                form,
                text=label_text,
                font=("Helvetica", 10, "bold"),
                bg=color_background,
                fg=color_text,
            )
            field_label.grid(row=row, column=0, sticky="w", pady=5)

            entry = Entry(form, width=30, font=("Helvetica", 10))
            entry.grid(row=row, column=1, pady=5, padx=(12, 0))
            self.entries[key] = entry

        if student:
            self.entries["id"].insert(0, student["Student_ID"])
            self.entries["id"].config(state="disabled")
            self.entries["name"].insert(0, student["Student_Name"])
            self.entries["attendance"].insert(0, student["Attendance"])
            self.entries["exam"].insert(0, student["Exam_Mark"])

        # This frame holds the coursework list and controls to add, change, or remove marks.
        coursework_frame = LabelFrame(
            form,
            text=f"  Coursework Marks (each out of {coursework_max})  ",
            font=("Helvetica", 10, "bold"),
            bg=color_background,
            fg=color_primary,
            padx=12,
            pady=10,
        )
        coursework_frame.grid(row=4, column=0, columnspan=2, pady=12, sticky="ew")

        self.coursework_listbox = Listbox(
            coursework_frame,
            height=5,
            width=26,
            font=("Helvetica", 10),
            exportselection=False,
        )
        self.coursework_listbox.grid(row=0, column=0, rowspan=3, padx=(0, 12))
        self.coursework_listbox.bind("<<ListboxSelect>>", self.select_coursework_item)

        score_label = Label(
            coursework_frame,
            text="Mark:",
            font=("Helvetica", 9, "bold"),
            bg=color_background,
            fg=color_text,
        )
        score_label.grid(row=0, column=1, sticky="w")

        self.score_entry = Entry(coursework_frame, width=8, font=("Helvetica", 10))
        self.score_entry.grid(row=0, column=2, sticky="w", padx=(4, 0))

        # These buttons add a new coursework mark, update a selected mark, or remove it.
        add_mark_button = Button(
            coursework_frame,
            text="+ Add Mark",
            bg=color_primary,
            fg="white",
            activebackground=color_primary_hover,
            activeforeground="white",
            font=("Helvetica", 9, "bold"),
            relief="flat",
            cursor="hand2",
            padx=8,
            pady=3,
            command=self.add_coursework_mark,
        )
        add_mark_button.grid(row=1, column=1, pady=4, padx=(0, 4), sticky="ew")

        update_mark_button = Button(
            coursework_frame,
            text="Update Mark",
            bg=color_accent,
            fg="white",
            activebackground=color_primary_hover,
            activeforeground="white",
            font=("Helvetica", 9, "bold"),
            relief="flat",
            cursor="hand2",
            padx=8,
            pady=3,
            command=self.update_coursework_mark,
        )
        update_mark_button.grid(row=1, column=2, pady=4, sticky="ew")

        remove_mark_button = Button(
            coursework_frame,
            text="Remove Selected",
            bg=color_danger,
            fg="white",
            activebackground=color_danger,
            activeforeground="white",
            font=("Helvetica", 9, "bold"),
            relief="flat",
            cursor="hand2",
            padx=8,
            pady=3,
            command=self.remove_coursework_mark,
        )
        remove_mark_button.grid(row=2, column=1, columnspan=2, pady=(2, 0), sticky="ew")

        self.refresh_coursework_list()

        # These buttons save the student record or close the form without saving.
        buttons = Frame(form, bg=color_background)
        buttons.grid(row=5, column=0, columnspan=2, pady=(8, 0))

        save_button = Button(
            buttons,
            text="Save Student",
            bg=color_primary,
            fg="white",
            activebackground=color_primary_hover,
            activeforeground="white",
            font=("Helvetica", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=16,
            pady=6,
            command=self.save_student_form,
        )
        save_button.pack(side="left", padx=6)

        cancel_button = Button(
            buttons,
            text="Cancel",
            bg="#cccccc",
            fg=color_text,
            activebackground="#b5b5b5",
            activeforeground=color_text,
            font=("Helvetica", 10),
            relief="flat",
            cursor="hand2",
            padx=16,
            pady=6,
            command=self.destroy,
        )
        cancel_button.pack(side="left", padx=6)

        self.wait_window(self)

    # This function updates the coursework listbox to show all stored marks.
    def refresh_coursework_list(self):
        self.coursework_listbox.delete(0, "end")
        for number, mark in enumerate(self.coursework_marks, start=1):
            self.coursework_listbox.insert("end", f"Coursework {number}:   {mark} / {coursework_max}")

    # This function loads the selected coursework score into the mark entry box.
    def select_coursework_item(self, event=None):
        selection = self.coursework_listbox.curselection()
        if selection:
            self.score_entry.delete(0, "end")
            self.score_entry.insert(0, self.coursework_marks[selection[0]])

    # This function checks that the coursework mark entered in the box is valid.
    def get_valid_coursework_score(self):
        try:
            return validate_number_input(self.score_entry.get(), "Coursework mark", 0, coursework_max)
        except ValueError as error:
            messagebox.showerror("Invalid Mark", str(error), parent=self)
            return None

    # This function adds a new coursework mark to the student's marks list.
    def add_coursework_mark(self):
        score = self.get_valid_coursework_score()
        if score is not None:
            self.coursework_marks.append(score)
            self.score_entry.delete(0, "end")
            self.refresh_coursework_list()

    # This function updates the selected coursework score with a new mark.
    def update_coursework_mark(self):
        selection = self.coursework_listbox.curselection()
        if not selection:
            messagebox.showinfo("Select Coursework", "Click a coursework in the list first.", parent=self)
            return
        score = self.get_valid_coursework_score()
        if score is not None:
            self.coursework_marks[selection[0]] = score
            self.refresh_coursework_list()

    # This function deletes the selected coursework mark from the student's list.
    def remove_coursework_mark(self):
        selection = self.coursework_listbox.curselection()
        if not selection:
            messagebox.showinfo("Select Coursework", "Click a coursework in the list first.", parent=self)
            return
        del self.coursework_marks[selection[0]]
        self.score_entry.delete(0, "end")
        self.refresh_coursework_list()

    # This function validates all inputs and saves the completed student record.
    def save_student_form(self):
        try:
            if self.student is None:
                student_id = validate_number_input(self.entries["id"].get(), "Student ID", 1000, 9999)
                if student_id in self.existing_ids:
                    raise ValueError("A student with that ID already exists in this class.")
            else:
                student_id = self.student["Student_ID"]

            name = self.entries["name"].get().strip()
            if not name:
                raise ValueError("Student name cannot be empty.")

            attendance = validate_number_input(self.entries["attendance"].get(), "Attendance", 0, 100)
            exam_mark = validate_number_input(self.entries["exam"].get(), "Exam mark", 0, exam_max)

            if not self.coursework_marks:
                raise ValueError("A student must have at least one coursework mark.")
        except ValueError as error:
            messagebox.showerror("Invalid Input", str(error), parent=self)
            return

        self.result = {
            "Student_ID": student_id,
            "Student_Name": name,
            "Attendance": attendance,
            "Coursework_Marks": list(self.coursework_marks),
            "Exam_Mark": exam_mark,
        }
        self.destroy()

# ----------------------------
#      MAIN APPLICATION
# ----------------------------
# This class controls the fixed 1000x800 window and switches between login,
# class selection, and the student manager screen.

class StudentManagerApp(Tk):
    def __init__(self):
        super().__init__()
        self.title(f"{app_title}")
        self.geometry("1000x600")
        self.resizable(False, False)
        self.configure(bg=color_background)
        self.iconbitmap(icon_path)

        self.data = load_data()
        self.current_class = None
        self.students = []
        self.failed_attempts = 0

        self.setup_widget_styles()
        self.container = Frame(self, bg=color_background)
        self.container.pack(fill="both", expand=True)
        self.show_login_screen()

    # This function sets up fonts, colours, and row heights for the table and inputs.
    def setup_widget_styles(self):
        style = Style(self)
        style.theme_use("clam")
        style.configure(
            "Treeview",
            rowheight=28,
            font=("Helvetica", 10),
            background=color_card,
            fieldbackground=color_card,
        )
        style.configure(
            "Treeview.Heading",
            font=("Helvetica", 10, "bold"),
            background=color_primary,
            foreground="white",
        )
        style.map(
            "Treeview",
            background=[("selected", "#e6d8ee")],
            foreground=[("selected", "#000000")],
        )
        style.configure("TCombobox", padding=4)

    # This function removes all widgets from the container before drawing another screen.
    def clear_screen(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    # This function draws the purple top bar shown on the classes and student screens.
    def build_top_header(self, subtitle, back_command=None):
        header = Frame(
            self.container,
            bg=color_primary,
            height=64,
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        if back_command:
            back_button = Button(
                header,
                text="<- Back to Classes",
                bg=color_primary_hover,
                fg="white",
                activebackground=color_accent,
                activeforeground="white",
                font=("Helvetica", 9, "bold"),
                relief="flat",
                cursor="hand2",
                padx=12,
                pady=6,
                command=back_command,
            )
            back_button.pack(side="left", padx=(16, 8))

        header_label = Label(
            header,
            text=f"{university_name}  |  {subtitle}",
            font=("Georgia", 15, "bold"),
            fg="white",
            bg=color_primary,
        )
        header_label.pack(side="left", padx=12)

        logout_button = Button(
            header,
            text="Log Out",
            bg=color_danger,
            fg="white",
            activebackground=color_danger,
            activeforeground="white",
            font=("Helvetica", 9, "bold"),
            relief="flat",
            cursor="hand2",
            padx=14,
            pady=6,
            command=self.show_login_screen,
        )
        logout_button.pack(side="right", padx=16)

    # ----------------------------
    #        LOGIN SCREEN
    # ----------------------------
    # This function displays the instructor login screen with username and password boxes,
    # error messages, and a countdown lockout after too many failed tries.
    
    def show_login_screen(self):
        self.clear_screen()
        self.failed_attempts = 0

        login_card = Frame(
            self.container,
            bg=color_card,
            padx=45,
            pady=40,
            highlightbackground="#d5d0c3",
            highlightthickness=2,
        )
        login_card.place(relx=0.5, rely=0.5, anchor="center")

        school_label = Label(
            login_card,
            text=university_name.upper(),
            font=("Georgia", 26, "bold"),
            fg=color_primary,
            bg=color_card,
        )
        school_label.pack()

        portal_label = Label(
            login_card,
            text=f"{app_title} - Instructor Login",
            font=("Helvetica", 12),
            fg=color_muted,
            bg=color_card,
        )
        portal_label.pack(pady=(2, 22))

        username_label = Label(
            login_card,
            text="Instructor Username",
            font=("Helvetica", 10, "bold"),
            fg=color_text,
            bg=color_card,
        )
        username_label.pack(anchor="w")

        self.username_entry = Entry(login_card, width=34, font=("Helvetica", 11))
        self.username_entry.pack(pady=(4, 14), ipady=3)

        password_label = Label(
            login_card,
            text="Password",
            font=("Helvetica", 10, "bold"),
            fg=color_text,
            bg=color_card,
        )
        password_label.pack(anchor="w")

        self.password_entry = Entry(login_card, width=34, font=("Helvetica", 11), show="*")
        self.password_entry.pack(pady=(4, 10), ipady=3)

        self.login_message = Label(
            login_card,
            text="",
            font=("Helvetica", 9, "bold"),
            fg=color_error,
            bg=color_card,
            wraplength=300,
        )
        self.login_message.pack(pady=(4, 8))

        # This button checks the instructor login details and opens the classes screen.
        self.login_button = Button(
            login_card,
            text="Sign In",
            bg=color_primary,
            fg="white",
            activebackground=color_primary_hover,
            activeforeground="white",
            font=("Helvetica", 11, "bold"),
            relief="flat",
            cursor="hand2",
            width=28,
            pady=8,
            command=self.check_login_details,
        )
        self.login_button.pack(pady=(6, 12))

        hint_label = Label(
            login_card,
            text=f"Demo Login: {instructor_username} / {instructor_password}",
            font=("Helvetica", 8),
            fg="#999999",
            bg=color_card,
        )
        hint_label.pack()

        self.password_entry.bind("<Return>", lambda event: self.check_login_details())
        self.username_entry.focus()

    # This function checks the entered credentials and locks the login form if attempts run out.
    def check_login_details(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()

        if not username or not password:
            self.login_message.config(text="Please enter both your username and password.")
            return

        if username == instructor_username and password == instructor_password:
            self.show_classes_screen()
            return

        self.failed_attempts += 1
        attempts_left = max_login_attempts - self.failed_attempts
        self.password_entry.delete(0, "end")

        if attempts_left <= 0:
            self.start_security_lockout(lockout_seconds)
        else:
            self.login_message.config(
                text=f"Incorrect username or password. {attempts_left} attempt(s) left."
            )

    # This function disables the login controls and counts down until the lockout ends.
    def start_security_lockout(self, seconds_left):
        if seconds_left > 0:
            self.login_message.config(
                text=f"Too many failed attempts. Try again in {seconds_left}s."
            )
            for widget in (self.username_entry, self.password_entry, self.login_button):
                widget.config(state="disabled")
            self.after(1000, lambda: self.start_security_lockout(seconds_left - 1))
        else:
            self.failed_attempts = 0
            for widget in (self.username_entry, self.password_entry, self.login_button):
                widget.config(state="normal")
            self.login_message.config(text="Lockout finished. You may try again.")
    
    # ----------------------------
    #       CLASSES SCREEN
    # ----------------------------
    # This function displays the classes handled by the instructor along with
    # buttons to open, add, edit, or delete a class.
    
    def show_classes_screen(self):
        self.clear_screen()
        self.build_top_header("Instructor Classes", back_command=None)

        body = Frame(
            self.container,
            bg=color_background,
            padx=28,
            pady=22,
        )
        body.pack(fill="both", expand=True)

        heading_label = Label(
            body,
            text="Classes You Handle",
            font=("Georgia", 18, "bold"),
            fg=color_primary,
            bg=color_background,
        )
        heading_label.pack(anchor="w")

        helper_label = Label(
            body,
            text="Select a class to open its student records, or add, edit, or delete a class.",
            font=("Helvetica", 10),
            fg=color_muted,
            bg=color_background,
        )
        helper_label.pack(anchor="w", pady=(2, 14))

        table_card = Frame(
            body,
            bg=color_card,
            padx=2,
            pady=2,
            highlightbackground="#d5d0c3",
            highlightthickness=1,
        )
        table_card.pack(fill="both", expand=True)

        self.class_table = Treeview(table_card, columns=("students", "average"), selectmode="browse")
        self.class_table.heading("#0", text="Class Name")
        self.class_table.heading("students", text="Students")
        self.class_table.heading("average", text="Class Average %")
        self.class_table.column("#0", width=420, anchor="w")
        self.class_table.column("students", width=160, anchor="center")
        self.class_table.column("average", width=160, anchor="center")
        self.class_table.pack(fill="both", expand=True)
        self.class_table.bind("<Double-1>", lambda event: self.open_selected_class())

        # These buttons open the selected class or add, rename, or delete a class.
        button_bar = Frame(body, bg=color_background)
        button_bar.pack(fill="x", pady=(16, 0))

        open_class_button = Button(
            button_bar,
            text="Open Class",
            bg=color_primary,
            fg="white",
            activebackground=color_primary_hover,
            activeforeground="white",
            font=("Helvetica", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=16,
            pady=8,
            command=self.open_selected_class,
        )
        open_class_button.pack(side="left", padx=(0, 8))

        add_class_button = Button(
            button_bar,
            text="+ Add Class",
            bg=color_accent,
            fg="white",
            activebackground=color_primary_hover,
            activeforeground="white",
            font=("Helvetica", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=16,
            pady=8,
            command=self.add_new_class,
        )
        add_class_button.pack(side="left", padx=(0, 8))

        edit_class_button = Button(
            button_bar,
            text="Edit Class",
            bg="#5d4970",
            fg="white",
            activebackground=color_primary_hover,
            activeforeground="white",
            font=("Helvetica", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=16,
            pady=8,
            command=self.edit_selected_class,
        )
        edit_class_button.pack(side="left", padx=(0, 8))

        delete_class_button = Button(
            button_bar,
            text="Delete Class",
            bg=color_danger,
            fg="white",
            activebackground=color_danger,
            activeforeground="white",
            font=("Helvetica", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=16,
            pady=8,
            command=self.delete_selected_class,
        )
        delete_class_button.pack(side="right")

        self.refresh_class_table()

    # This function refreshes the class list table with student counts and averages.
    def refresh_class_table(self):
        self.class_table.delete(*self.class_table.get_children())
        for class_name, students in self.data["Classes"].items():
            self.class_table.insert(
                "",
                "end",
                iid=class_name,
                text=f"  {class_name}",
                values=(len(students), f"{calculate_class_average(students):.1f}%"),
            )

    # This function creates a new class after checking the name is not blank or duplicate.
    def add_new_class(self):
        name = simpledialog.askstring("Add Class", "Enter class name:", parent=self)
        if name is None:
            return
        name = name.strip()
        if not name:
            messagebox.showerror("Invalid Name", "Class name cannot be empty.")
        elif name in self.data["Classes"]:
            messagebox.showerror("Duplicate Class", "A class with that name already exists.")
        else:
            self.data["Classes"][name] = []
            save_data(self.data)
            self.refresh_class_table()

    # This function edits the name of the selected class while keeping its students.
    def edit_selected_class(self):
        selection = self.class_table.selection()
        if not selection:
            messagebox.showinfo("Select Class", "Select a class to edit first.")
            return

        old_name = selection[0]
        new_name = simpledialog.askstring(
            "Edit Class",
            f"Enter a new name for '{old_name}':",
            initialvalue=old_name,
            parent=self,
        )
        if new_name is None:
            return
        new_name = new_name.strip()
        if not new_name:
            messagebox.showerror("Invalid Name", "Class name cannot be empty.")
        elif new_name != old_name and new_name in self.data["Classes"]:
            messagebox.showerror("Duplicate Class", "Another class already uses that name.")
        elif new_name != old_name:
            self.data["Classes"][new_name] = self.data["Classes"].pop(old_name)
            save_data(self.data)
            self.refresh_class_table()

    # This function deletes the selected class and its students after confirmation.
    def delete_selected_class(self):
        selection = self.class_table.selection()
        if not selection:
            messagebox.showinfo("Select Class", "Select a class to delete first.")
            return
        class_name = selection[0]
        if messagebox.askyesno("Delete Class", f"Delete '{class_name}' and all of its students?"):
            del self.data["Classes"][class_name]
            save_data(self.data)
            self.refresh_class_table()

    # This function opens the student manager view for the selected class.
    def open_selected_class(self):
        selection = self.class_table.selection()
        if not selection:
            messagebox.showinfo("Select Class", "Select a class to open first.")
            return
        self.current_class = selection[0]
        self.students = self.data["Classes"][self.current_class]
        self.show_student_manager_screen()

    # ----------------------------
    #    STUDENT MANAGER SCREEN
    # ----------------------------
    # This function draws the main student manager with search, score/attendance
    # buttons, sorting controls, add/update/delete buttons, and the student table.

    def show_student_manager_screen(self):
        self.clear_screen()
        self.build_top_header(f"Class: {self.current_class}", back_command=self.show_classes_screen)

        body = Frame(
            self.container,
            bg=color_background,
            padx=18,
            pady=14,
        )
        body.pack(fill="both", expand=True)

        controls_card = Frame(
            body,
            bg=color_card,
            padx=12,
            pady=10,
            highlightbackground="#d5d0c3",
            highlightthickness=1,
        )
        controls_card.pack(fill="x", pady=(0, 10))

        # This first row holds student search and quick view buttons for scores and attendance.
        row_one = Frame(controls_card, bg=color_card)
        row_one.pack(fill="x", pady=(0, 8))

        search_label = Label(
            row_one,
            text="Find Student:",
            font=("Helvetica", 10, "bold"),
            bg=color_card,
            fg=color_text,
        )
        search_label.pack(side="left")

        self.search_entry = Entry(row_one, width=18, font=("Helvetica", 10))
        self.search_entry.pack(side="left", padx=(6, 4))
        self.search_entry.bind("<Return>", lambda event: self.search_individual_student())

        find_button = Button(
            row_one,
            text="Find",
            bg=color_primary,
            fg="white",
            activebackground=color_primary_hover,
            activeforeground="white",
            font=("Helvetica", 9, "bold"),
            relief="flat",
            cursor="hand2",
            padx=10,
            pady=3,
            command=self.search_individual_student,
        )
        find_button.pack(side="left", padx=(0, 10))

        # These buttons switch the table between all students, highest/lowest scores,
        # and highest/lowest attendance.
        view_button_specs = [
            ("All Students", self.view_all_students, "#555555"),
            ("Highest Score", lambda: self.show_top_or_bottom("Overall %", True), color_primary),
            ("Lowest Score", lambda: self.show_top_or_bottom("Overall %", False), color_accent),
            ("High Attendance", lambda: self.show_top_or_bottom("Attendance", True), color_primary),
            ("Low Attendance", lambda: self.show_top_or_bottom("Attendance", False), color_accent),
        ]
        for btn_text, btn_command, btn_bg in view_button_specs:
            view_btn = Button(
                row_one,
                text=btn_text,
                bg=btn_bg,
                fg="white",
                activebackground=color_primary_hover,
                activeforeground="white",
                font=("Helvetica", 9, "bold"),
                relief="flat",
                cursor="hand2",
                padx=8,
                pady=3,
                command=btn_command,
            )
            view_btn.pack(side="left", padx=2)

        # This second row holds sorting controls on the left and add/update/delete buttons on the right.
        row_two = Frame(controls_card, bg=color_card)
        row_two.pack(fill="x")

        sort_label = Label(
            row_two,
            text="Sort By:",
            font=("Helvetica", 10, "bold"),
            bg=color_card,
            fg=color_text,
        )
        sort_label.pack(side="left")

        self.sort_field = Combobox(row_two, values=list(sort_options), state="readonly", width=15)
        self.sort_field.current(0)
        self.sort_field.pack(side="left", padx=5)

        self.sort_order = Combobox(row_two, values=["Ascending", "Descending"], state="readonly", width=12)
        self.sort_order.current(0)
        self.sort_order.pack(side="left", padx=(0, 5))

        sort_button = Button(
            row_two,
            text="Sort",
            bg="#555555",
            fg="white",
            activebackground="#3b3b3b",
            activeforeground="white",
            font=("Helvetica", 9, "bold"),
            relief="flat",
            cursor="hand2",
            padx=10,
            pady=3,
            command=self.sort_student_table,
        )
        sort_button.pack(side="left")

        # These buttons add a new student, update a selected student, or delete a student.
        delete_student_button = Button(
            row_two,
            text="Delete Student",
            bg=color_danger,
            fg="white",
            activebackground=color_danger,
            activeforeground="white",
            font=("Helvetica", 9, "bold"),
            relief="flat",
            cursor="hand2",
            padx=11,
            pady=4,
            command=self.delete_selected_student,
        )
        delete_student_button.pack(side="right", padx=(4, 0))

        update_student_button = Button(
            row_two,
            text="Update Student",
            bg=color_accent,
            fg="white",
            activebackground=color_primary_hover,
            activeforeground="white",
            font=("Helvetica", 9, "bold"),
            relief="flat",
            cursor="hand2",
            padx=11,
            pady=4,
            command=self.open_update_student_form,
        )
        update_student_button.pack(side="right", padx=4)

        add_student_button = Button(
            row_two,
            text="+ Add Student",
            bg=color_primary,
            fg="white",
            activebackground=color_primary_hover,
            activeforeground="white",
            font=("Helvetica", 9, "bold"),
            relief="flat",
            cursor="hand2",
            padx=11,
            pady=4,
            command=self.open_add_student_form,
        )
        add_student_button.pack(side="right", padx=4)

        info_bar = Frame(body, bg=color_background)
        info_bar.pack(fill="x", pady=(2, 4))

        self.view_label = Label(
            info_bar,
            text="",
            font=("Helvetica", 11, "bold"),
            fg=color_primary,
            bg=color_background,
        )
        self.view_label.pack(side="left")

        tip_label = Label(
            info_bar,
            text="Double-click a student row to view their full profile.",
            font=("Helvetica", 9, "italic"),
            fg=color_muted,
            bg=color_background,
        )
        tip_label.pack(side="right")

        # This frame holds the rows and columns table of student records.
        table_frame = Frame(
            body,
            bg=color_card,
            highlightbackground="#d5d0c3",
            highlightthickness=1,
        )
        table_frame.pack(fill="both", expand=True)

        columns = ("id", "name", "coursework", "exam", "percentage", "grade", "attendance")
        headings = ("Student ID", "Student Name", "Coursework", "Exam Mark", "Overall %", "Grade", "Attendance")
        widths = (95, 230, 115, 100, 100, 75, 100)

        self.table = Treeview(table_frame, columns=columns, show="headings", selectmode="browse")
        for column, heading, width in zip(columns, headings, widths):
            self.table.heading(column, text=heading)
            self.table.column(column, width=width, anchor="w" if column == "name" else "center")

        scrollbar = Scrollbar(table_frame, orient="vertical", command=self.table.yview)
        self.table.configure(yscrollcommand=scrollbar.set)
        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.table.tag_configure("grade_A", background="#e6f4ea")
        self.table.tag_configure("grade_F", background="#fce8e6")
        self.table.bind("<Double-1>", self.handle_table_double_click)

        summary_bar = Frame(
            body,
            bg=color_card,
            padx=14,
            pady=8,
            highlightbackground="#d5d0c3",
            highlightthickness=1,
        )
        summary_bar.pack(fill="x", pady=(8, 0))

        self.summary_label = Label(
            summary_bar,
            text="",
            font=("Helvetica", 10, "bold"),
            fg=color_text,
            bg=color_card,
        )
        self.summary_label.pack(side="left")

        self.view_all_students()

    # This function fills the table with student rows and updates the heading and class average.
    def refresh_student_table(self, students=None, heading="All Student Records"):
        if students is None:
            students = self.students

        self.table.delete(*self.table.get_children())
        for student in students:
            percentage = calculate_overall_percentage(student)
            grade = get_letter_grade(percentage)
            self.table.insert(
                "",
                "end",
                iid=str(student["Student_ID"]),
                tags=(f"grade_{grade}",),
                values=(
                    student["Student_ID"],
                    student["Student_Name"],
                    f"{calculate_coursework_total(student)} / {coursework_max * len(student['Coursework_Marks'])}",
                    f"{student['Exam_Mark']} / {exam_max}",
                    f"{percentage:.1f}%",
                    grade,
                    f"{student['Attendance']}%",
                ),
            )

        self.view_label.config(text=f"{heading}  ({len(students)} shown)")
        self.summary_label.config(
            text=f"Students in Class: {len(self.students)}     |     "
                 f"Class Average: {calculate_class_average(self.students):.1f}%"
        )

    # ----------------------------
    #     VIEW & FILTER ACTIONS
    # ----------------------------
    
    # This function shows all students in the active class.
    def view_all_students(self):
        self.refresh_student_table(self.students, "All Student Records")

    # This function shows the student(s) with the highest or lowest overall score or attendance.
    def show_top_or_bottom(self, field, highest):
        if not self.students:
            messagebox.showinfo("Empty Class", "There are no students in this class yet.")
            return

        value_of = sort_options[field]
        target = (max if highest else min)(value_of(s) for s in self.students)
        matches = [s for s in self.students if value_of(s) == target]
        label = ("Highest" if highest else "Lowest") + (
            " Overall Score" if field == "Overall %" else " Attendance"
        )
        self.refresh_student_table(matches, label)

    # This function searches for a student by ID or name and opens their profile on a single match.
    def search_individual_student(self):
        query = self.search_entry.get().strip().lower()
        if not query:
            messagebox.showinfo("Search Student", "Type a student name or ID first.")
            return

        matches = [
            s for s in self.students
            if query == str(s["Student_ID"]) or query in s["Student_Name"].lower()
        ]
        if not matches:
            messagebox.showinfo("No Match", f"No student found matching '{query}'.")
            return

        self.refresh_student_table(matches, f"Search Results for '{query}'")
        if len(matches) == 1:
            self.show_student_profile(matches[0])

    # This function sorts the student table by the chosen column and order.
    def sort_student_table(self):
        key_function = sort_options[self.sort_field.get()]
        descending = self.sort_order.get() == "Descending"
        sorted_students = sorted(self.students, key=key_function, reverse=descending)
        self.refresh_student_table(
            sorted_students,
            f"Sorted by {self.sort_field.get()} ({self.sort_order.get()})",
        )

    # ----------------------------
    #      STUDENT ACTIONS
    # ----------------------------
    
    # This function returns the student dictionary for the currently selected row.
    def get_selected_student(self):
        selection = self.table.selection()
        if not selection:
            return None
        student_id = int(selection[0])
        for student in self.students:
            if student["Student_ID"] == student_id:
                return student
        return None

    # This function opens the form to add a new student and saves it if confirmed.
    def open_add_student_form(self):
        existing_ids = {s["Student_ID"] for s in self.students}
        dialog = StudentFormDialog(self, existing_ids)
        if dialog.result:
            self.students.append(dialog.result)
            save_data(self.data)
            self.view_all_students()

    # This function opens the form to edit a student's name, attendance, coursework, or exam mark.
    def open_update_student_form(self, student=None):
        if student is None:
            student = self.get_selected_student()
        if not student:
            messagebox.showinfo("Select Student", "Select a student in the table first.")
            return

        existing_ids = {s["Student_ID"] for s in self.students}
        dialog = StudentFormDialog(self, existing_ids, student=student)
        if dialog.result:
            index = self.students.index(student)
            self.students[index] = dialog.result
            save_data(self.data)
            self.view_all_students()

    # This function deletes the selected student from the class after confirmation.
    def delete_selected_student(self):
        student = self.get_selected_student()
        if not student:
            messagebox.showinfo("Select Student", "Select a student in the table first.")
            return

        if messagebox.askyesno(
            "Delete Student",
            f"Remove {student['Student_Name']} (ID: {student['Student_ID']}) from {self.current_class}?",
        ):
            self.students.remove(student)
            save_data(self.data)
            self.view_all_students()

    # ----------------------------
    #       STUDENT PROFILE
    # ----------------------------

    # This function opens the student's profile window when their row is double-clicked.
    def handle_table_double_click(self, event):
        if self.table.identify_row(event.y):
            student = self.get_selected_student()
            if student:
                self.show_student_profile(student)

    # This function displays a profile window with the student's ID, attendance, marks, and grade.
    def show_student_profile(self, student):
        profile = Toplevel(self)
        profile.title(f"Student Profile - {student['Student_Name']}")
        profile.configure(bg=color_background)
        profile.resizable(False, False)
        profile.transient(self)
        profile.iconbitmap(icon_path)

        percentage = calculate_overall_percentage(student)
        grade = get_letter_grade(percentage)

        header = Frame(
            profile,
            bg=color_primary,
            padx=22,
            pady=16,
        )
        header.pack(fill="x")

        initials = "".join(part[0].upper() for part in student["Student_Name"].split()[:2])
        avatar = Label(
            header,
            text=initials or "ST",
            font=("Georgia", 18, "bold"),
            fg="white",
            bg=color_accent,
            width=4,
            height=2,
        )
        avatar.pack(side="left", padx=(0, 14))

        title_box = Frame(header, bg=color_primary)
        title_box.pack(side="left")

        name_label = Label(
            title_box,
            text=student["Student_Name"],
            font=("Georgia", 16, "bold"),
            fg="white",
            bg=color_primary,
        )
        name_label.pack(anchor="w")

        id_label = Label(
            title_box,
            text=f"Student ID: {student['Student_ID']}  |  Class: {self.current_class}",
            font=("Helvetica", 10),
            fg="#efe6f5",
            bg=color_primary,
        )
        id_label.pack(anchor="w", pady=(2, 0))

        card = Frame(
            profile,
            bg=color_card,
            padx=22,
            pady=16,
            highlightbackground="#d5d0c3",
            highlightthickness=1,
        )
        card.pack(fill="both", padx=18, pady=14)

        stats_row = Frame(card, bg=color_card)
        stats_row.pack(fill="x", pady=(0, 12))

        for stat_label, stat_value in [
            ("Overall %", f"{percentage:.1f}%"),
            ("Grade", grade),
            ("Attendance", f"{student['Attendance']}%"),
        ]:
            stat_box = Frame(stats_row, bg=color_background, padx=14, pady=8)
            stat_box.pack(side="left", expand=True, fill="x", padx=4)

            s_title = Label(
                stat_box,
                text=stat_label,
                font=("Helvetica", 9),
                fg=color_muted,
                bg=color_background,
            )
            s_title.pack()

            s_value = Label(
                stat_box,
                text=stat_value,
                font=("Georgia", 13, "bold"),
                fg=color_primary,
                bg=color_background,
            )
            s_value.pack()

        breakdown_title = Label(
            card,
            text="Marks Breakdown",
            font=("Helvetica", 11, "bold"),
            fg=color_primary,
            bg=color_card,
        )
        breakdown_title.pack(anchor="w", pady=(4, 6))

        for number, mark in enumerate(student["Coursework_Marks"], start=1):
            cw_row = Label(
                card,
                text=f"- Coursework {number}:  {mark} / {coursework_max}",
                font=("Helvetica", 10),
                fg=color_text,
                bg=color_card,
            )
            cw_row.pack(anchor="w", pady=2)

        cw_total_row = Label(
            card,
            text=f"- Coursework Total:  {calculate_coursework_total(student)} / {coursework_max * len(student['Coursework_Marks'])}",
            font=("Helvetica", 10, "bold"),
            fg=color_text,
            bg=color_card,
        )
        cw_total_row.pack(anchor="w", pady=(6, 2))

        exam_row = Label(
            card,
            text=f"- Exam Mark:  {student['Exam_Mark']} / {exam_max}",
            font=("Helvetica", 10, "bold"),
            fg=color_text,
            bg=color_card,
        )
        exam_row.pack(anchor="w", pady=2)

        # These buttons open the edit form for this student or close the profile window.
        button_row = Frame(profile, bg=color_background)
        button_row.pack(pady=(0, 16))

        edit_profile_button = Button(
            button_row,
            text="Edit Student",
            bg=color_primary,
            fg="white",
            activebackground=color_primary_hover,
            activeforeground="white",
            font=("Helvetica", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=16,
            pady=6,
            command=lambda: (profile.destroy(), self.open_update_student_form(student)),
        )
        edit_profile_button.pack(side="left", padx=6)

        close_profile_button = Button(
            button_row,
            text="Close",
            bg="#cccccc",
            fg=color_text,
            activebackground="#b5b5b5",
            activeforeground=color_text,
            font=("Helvetica", 10),
            relief="flat",
            cursor="hand2",
            padx=16,
            pady=6,
            command=profile.destroy,
        )
        close_profile_button.pack(side="left", padx=6)

# ----------------------------
#        START PROGRAM
# ----------------------------
# This block creates the application window and starts the Tkinter event loop.
if __name__ == "__main__":
    app = StudentManagerApp()
    app.mainloop()