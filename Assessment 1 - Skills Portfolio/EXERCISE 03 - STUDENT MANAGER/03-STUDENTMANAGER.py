from tkinter import *
from tkinter import messagebox, simpledialog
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

