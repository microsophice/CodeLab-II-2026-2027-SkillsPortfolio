from tkinter import *
from tkinter import messagebox, simpledialog
from tkinter.ttk import Style, Treeview
import json
import os
import random

# ----------------------------
#         FILE PATHS
# ----------------------------
student_marks_path = os.path.join(os.path.dirname(__file__),
                                  "A1 - Resources",
                                  "StudentMarks.json"
                                  )

# ----------------------------
#       APP CONSTRAINTS
# ----------------------------
data_file = "StudentMarks.json"
university_name = "Ivy University"
app_title = "Exercise 03 - Student Manager"
default_class_name = "Computer Science 101"
instructor_username = "instructor"
instructor_password = "ivy123"
max_login_attempts = 3
lockout_seconds = 30
coursework_max = 20
exam_max = 100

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
def format_student_record(raw_student):
    if "Coursework_Marks" in raw_student:
        coursework_marks = list(raw_student["Coursework_Marks"])
    else:
        coursework_marks = [
            value for key, value in raw_student.items()
            if key.startswith("Coursework_Mark_")
        ]

    return {
        "Student_ID": int(raw_student["Student_ID"]),
        "Student_Name": raw_student["Student_Name"],
        "Attendance": raw_student.get("Attendance", 100),
        "Coursework_Marks": coursework_marks,
        "Exam_Mark": raw_student["Exam_Mark"],
    }

def load_data():
    try:
        with open(data_file, "r") as file:
            raw_data = json.load(file)
    except (json.JSONDecodeError, OSError):
        messagebox.showerror("Load Error", f"Could not read {data_file}. Starting with empty data.")
        return {"Classes": {default_class_name: []}}

    if "Classes" not in raw_data:
        raw_data = {"Classes": {default_class_name: raw_data.get("Student Records", [])}}

    for class_name, students in raw_data["Classes"].items():
        raw_data["Classes"][class_name] = [format_student_record(s) for s in students]
    return raw_data

def save_data(data):
    try:
        with open(data_file, "w") as file:
            json.dump(data, file, indent=4)
    except OSError:
        messagebox.showerror("Save Error", f"Could not write to {data_file}.")

# ----------------------------
#      MARK CALCULATIONS
# ----------------------------
def calculate_coursework_total(student):
    return sum(student["Coursework_Marks"])

def calculate_max_marks(student):
    return coursework_max * len(student["Coursework_Marks"]) + exam_max

def calculate_overall_percentage(student):
    total_available = calculate_max_marks(student)
    if total_available == 0:
        return 0.0
    return (calculate_coursework_total(student) + student["Exam_Mark"]) / total_available * 100

def get_letter_grade(percentage):
    if percentage >= 70:
        return "A", ""
    if percentage >= 60:
        return "B", ""
    if percentage >= 50:
        return "C", ""
    if percentage >= 40:
        return "D", ""
    return "F", ""

def calculate_class_average(students):
    if not students:
        return 0.0
    return sum(calculate_overall_percentage(s) for s in students) / len(students)

# ----------------------------
#      INPUT VALIDATION
# ----------------------------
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
class StudentFormDialog(Toplevel):
    def __init__(self, parent, existing_ids, student=None):
        super().__init__(parent)
        self.title("Update Student Details" if student else "Add New Student")
        self.configure(bg=color_background)
        self.resizable(False, False)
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

    def refresh_coursework_list(self):
        self.coursework_listbox.delete(0, "end")
        for number, mark in enumerate(self.coursework_marks, start=1):
            self.coursework_listbox.insert("end", f"Coursework {number}:   {mark} / {coursework_max}")

    def select_coursework_item(self, event=None):
        selection = self.coursework_listbox.curselection()
        if selection:
            self.score_entry.delete(0, "end")
            self.score_entry.insert(0, self.coursework_marks[selection[0]])

    def get_valid_coursework_score(self):
        try:
            return validate_number_input(self.score_entry.get(), "Coursework mark", 0, coursework_max)
        except ValueError as error:
            messagebox.showerror("Invalid Mark", str(error), parent=self)
            return None

    def add_coursework_mark(self):
        score = self.get_valid_coursework_score()
        if score is not None:
            self.coursework_marks.append(score)
            self.score_entry.delete(0, "end")
            self.refresh_coursework_list()

    def update_coursework_mark(self):
        selection = self.coursework_listbox.curselection()
        if not selection:
            messagebox.showinfo("Select Coursework", "Click a coursework in the list first.", parent=self)
            return
        score = self.get_valid_coursework_score()
        if score is not None:
            self.coursework_marks[selection[0]] = score
            self.refresh_coursework_list()

    def remove_coursework_mark(self):
        selection = self.coursework_listbox.curselection()
        if not selection:
            messagebox.showinfo("Select Coursework", "Click a coursework in the list first.", parent=self)
            return
        del self.coursework_marks[selection[0]]
        self.score_entry.delete(0, "end")
        self.refresh_coursework_list()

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
class StudentManagerApp(Tk):
    def __init__(self):
        super().__init__()
        self.title(f"{app_title}")
        self.geometry("1000x600")
        self.resizable(False, False)
        self.configure(bg=color_background)

        self.data = load_data()
        self.current_class = None
        self.students = []
        self.failed_attempts = 0

        self.setup_widget_styles()
        self.container = Frame(self, bg=color_background)
        self.container.pack(fill="both", expand=True)
        self.show_login_screen()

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

    def clear_screen(self):
        for widget in self.container.winfo_children():
            widget.destroy()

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

    def open_selected_class(self):
        selection = self.class_table.selection()
        if not selection:
            messagebox.showinfo("Select Class", "Select a class to open first.")
            return
        self.current_class = selection[0]
        self.students = self.data["Classes"][self.current_class]
        self.show_student_manager_screen()
        