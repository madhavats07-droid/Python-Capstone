
import tkinter as tk
from tkinter import ttk, messagebox

from backend.task_manager import (
    load_tasks,
    add_task,
    update_task_status,
    delete_task,
    get_task_summary
)

from backend.schedule_manager import (
    load_schedule,
    add_schedule,
    delete_schedule
)

from backend.analytics import create_task_chart


class ChronoTrackApp:

    def __init__(self, root):
        self.root = root
        self.root.title("ChronoTrack | Productivity Manager")
        self.root.geometry("1100x720")
        self.root.minsize(950, 620)
        self.root.configure(bg="#F4F6FA")

        self.colors = {
            "navy": "#172B4D",
            "blue": "#3768D8",
            "light_blue": "#EAF0FF",
            "background": "#F4F6FA",
            "white": "#FFFFFF",
            "text": "#24344D",
            "muted": "#8492A6",
            "green": "#159D73",
            "red": "#D9534F",
            "border": "#E5EAF1"
        }

        self.create_style()
        self.create_layout()
        self.show_dashboard()

    # ---------------- STYLE ----------------

    def create_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="white",
            foreground="#24344D",
            rowheight=35,
            fieldbackground="white",
            font=("Segoe UI", 10),
            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",
            background="#EDF1F7",
            foreground="#24344D",
            font=("Segoe UI", 10, "bold"),
            padding=9,
            borderwidth=0
        )

        style.map(
            "Treeview",
            background=[("selected", "#DCE7FF")],
            foreground=[("selected", "#172B4D")]
        )

        style.configure(
            "TCombobox",
            padding=7,
            font=("Segoe UI", 10)
        )

        style.configure(
            "TNotebook",
            background="white",
            borderwidth=0
        )

    # ---------------- MAIN LAYOUT ----------------

    def create_layout(self):

        self.sidebar = tk.Frame(
            self.root,
            bg=self.colors["navy"],
            width=220
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar,
            text="◈ ChronoTrack",
            font=("Segoe UI", 20, "bold"),
            bg=self.colors["navy"],
            fg="white"
        ).pack(pady=(30, 5))

        tk.Label(
            self.sidebar,
            text="PERSONAL PRODUCTIVITY",
            font=("Segoe UI", 8, "bold"),
            bg=self.colors["navy"],
            fg="#9DAEC8"
        ).pack(pady=(0, 35))

        self.nav_button("Dashboard", self.show_dashboard)
        self.nav_button("Manage Tasks", self.show_tasks)
        self.nav_button("Daily Schedule", self.show_schedule)
        self.nav_button("Reports", self.show_reports)

        tk.Label(
            self.sidebar,
            text="VERSION 1.0",
            font=("Segoe UI", 9),
            bg=self.colors["navy"],
            fg="#9DAEC8"
        ).pack(side="bottom", pady=22)

        self.content = tk.Frame(
            self.root,
            bg=self.colors["background"]
        )
        self.content.pack(side="right", fill="both", expand=True)

        self.header = tk.Frame(
            self.content,
            bg="white",
            height=75
        )
        self.header.pack(fill="x")
        self.header.pack_propagate(False)

        self.page_title = tk.Label(
            self.header,
            text="Dashboard",
            font=("Segoe UI", 19, "bold"),
            bg="white",
            fg=self.colors["navy"]
        )
        self.page_title.pack(side="left", padx=30)

        tk.Label(
            self.header,
            text="Productivity made simple",
            font=("Segoe UI", 10),
            bg="white",
            fg=self.colors["muted"]
        ).pack(side="right", padx=30)

        self.page = tk.Frame(
            self.content,
            bg=self.colors["background"]
        )
        self.page.pack(fill="both", expand=True, padx=25, pady=22)

    def nav_button(self, text, command):

        button = tk.Button(
            self.sidebar,
            text="   " + text,
            command=command,
            font=("Segoe UI", 11),
            bg=self.colors["navy"],
            fg="white",
            activebackground="#29436B",
            activeforeground="white",
            relief="flat",
            anchor="w",
            padx=15,
            pady=13,
            cursor="hand2"
        )

        button.pack(fill="x", padx=12, pady=4)

    def clear_page(self, title):

        for widget in self.page.winfo_children():
            widget.destroy()

        self.page_title.config(text=title)

    # ---------------- COMMON COMPONENTS ----------------

    def create_button(self, parent, text, command, color=None):

        if color is None:
            color = self.colors["blue"]

        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg="white",
            activebackground="#294FAE",
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=15,
            pady=9,
            cursor="hand2"
        )

    def create_card(self, parent, title, value, color):

        card = tk.Frame(
            parent,
            bg="white",
            highlightbackground=self.colors["border"],
            highlightthickness=1
        )

        tk.Label(
            card,
            text=title,
            font=("Segoe UI", 10),
            bg="white",
            fg=self.colors["muted"]
        ).pack(anchor="w", padx=18, pady=(15, 5))

        tk.Label(
            card,
            text=str(value),
            font=("Segoe UI", 25, "bold"),
            bg="white",
            fg=color
        ).pack(anchor="w", padx=18, pady=(0, 15))

        return card

    def create_table(self, parent, columns, widths=None):

        table = ttk.Treeview(
            parent,
            columns=columns,
            show="headings",
            height=10
        )

        for i, column in enumerate(columns):
            table.heading(column, text=column)

            width = 130
            if widths and i < len(widths):
                width = widths[i]

            table.column(
                column,
                width=width,
                anchor="center"
            )

        table.pack(fill="both", expand=True, padx=15, pady=12)

        return table

    # ---------------- DASHBOARD ----------------

    def show_dashboard(self):

        self.clear_page("Dashboard")

        tk.Label(
            self.page,
            text="Welcome to ChronoTrack",
            font=("Segoe UI", 21, "bold"),
            bg=self.colors["background"],
            fg=self.colors["navy"]
        ).pack(anchor="w")

        tk.Label(
            self.page,
            text="Manage your work and keep track of your daily progress.",
            font=("Segoe UI", 10),
            bg=self.colors["background"],
            fg=self.colors["muted"]
        ).pack(anchor="w", pady=(4, 22))

        total, completed, pending = get_task_summary()

        cards = tk.Frame(self.page, bg=self.colors["background"])
        cards.pack(fill="x", pady=5)

        card_data = [
            ("TOTAL TASKS", total, self.colors["blue"]),
            ("COMPLETED", completed, self.colors["green"]),
            ("PENDING", pending, "#E39A32")
        ]

        for title, value, color in card_data:
            card = self.create_card(cards, title, value, color)
            card.pack(side="left", fill="both", expand=True, padx=(0, 12))

        section = tk.Frame(self.page, bg="white")
        section.pack(fill="both", expand=True, pady=22)

        tk.Label(
            section,
            text="Recent Tasks",
            font=("Segoe UI", 14, "bold"),
            bg="white",
            fg=self.colors["navy"]
        ).pack(anchor="w", padx=18, pady=15)

        columns = ("ID", "Task", "Category", "Priority", "Status")

        table = self.create_table(
            section,
            columns,
            [55, 250, 130, 100, 120]
        )

        tasks = load_tasks()

        for task in tasks[-8:]:
            table.insert(
                "",
                tk.END,
                values=(
                    task["id"],
                    task["title"],
                    task["category"],
                    task["priority"],
                    task["status"]
                )
            )

        self.create_button(
            self.page,
            "Manage Tasks",
            self.show_tasks
        ).pack(anchor="e")

    # ---------------- TASK MANAGEMENT ----------------

    def show_tasks(self):

        self.clear_page("Manage Tasks")

        tk.Label(
            self.page,
            text="Task Management",
            font=("Segoe UI", 20, "bold"),
            bg=self.colors["background"],
            fg=self.colors["navy"]
        ).pack(anchor="w")

        tk.Label(
            self.page,
            text="Add, update and organize your tasks.",
            font=("Segoe UI", 10),
            bg=self.colors["background"],
            fg=self.colors["muted"]
        ).pack(anchor="w", pady=(4, 15))

        form = tk.Frame(self.page, bg="white")
        form.pack(fill="x", pady=8)

        tk.Label(form, text="Task Name", bg="white").grid(
            row=0, column=0, padx=12, pady=(12, 5), sticky="w"
        )

        self.task_entry = tk.Entry(
            form,
            font=("Segoe UI", 10),
            width=23,
            relief="solid",
            bd=1
        )
        self.task_entry.grid(row=1, column=0, padx=12, pady=(0, 15))

        tk.Label(form, text="Category", bg="white").grid(
            row=0, column=1, padx=10, pady=(12, 5), sticky="w"
        )

        self.category_box = ttk.Combobox(
            form,
            values=["Study", "Project", "Personal", "Other"],
            state="readonly",
            width=15
        )
        self.category_box.set("Study")
        self.category_box.grid(row=1, column=1, padx=10, pady=(0, 15))

        tk.Label(form, text="Priority", bg="white").grid(
            row=0, column=2, padx=10, pady=(12, 5), sticky="w"
        )

        self.priority_box = ttk.Combobox(
            form,
            values=["Low", "Normal", "High"],
            state="readonly",
            width=12
        )
        self.priority_box.set("Normal")
        self.priority_box.grid(row=1, column=2, padx=10, pady=(0, 15))

        self.create_button(
            form,
            " + Add Task ",
            self.add_new_task
        ).grid(row=1, column=3, padx=12, pady=(0, 15))

        table_frame = tk.Frame(self.page, bg="white")
        table_frame.pack(fill="both", expand=True, pady=12)

        columns = (
            "ID", "Task", "Category",
            "Priority", "Status", "Date"
        )

        self.task_table = self.create_table(
            table_frame,
            columns,
            [45, 220, 110, 90, 100, 110]
        )

        buttons = tk.Frame(self.page, bg=self.colors["background"])
        buttons.pack(fill="x", pady=8)

        self.create_button(
            buttons,
            "Mark Completed",
            lambda: self.change_status("Completed"),
            self.colors["green"]
        ).pack(side="left", padx=4)

        self.create_button(
            buttons,
            "Mark Pending",
            lambda: self.change_status("Pending"),
            "#64748B"
        ).pack(side="left", padx=4)

        self.create_button(
            buttons,
            "Delete Task",
            self.remove_task,
            self.colors["red"]
        ).pack(side="left", padx=4)

        self.create_button(
            buttons,
            "Refresh",
            self.refresh_tasks
        ).pack(side="right", padx=4)

        self.refresh_tasks()

    def add_new_task(self):

        title = self.task_entry.get().strip()
        category = self.category_box.get()
        priority = self.priority_box.get()

        if not title:
            messagebox.showwarning("Warning", "Enter a task name.")
            return

        add_task(title, category, priority)

        self.task_entry.delete(0, tk.END)
        self.refresh_tasks()

        messagebox.showinfo("Success", "Task added successfully.")

    def refresh_tasks(self):

        if not hasattr(self, "task_table"):
            return

        for item in self.task_table.get_children():
            self.task_table.delete(item)

        for task in load_tasks():
            self.task_table.insert(
                "",
                tk.END,
                values=(
                    task["id"],
                    task["title"],
                    task["category"],
                    task["priority"],
                    task["status"],
                    task["date"]
                )
            )

    def change_status(self, status):

        selected = self.task_table.selection()

        if not selected:
            messagebox.showwarning("Warning", "Select a task first.")
            return

        task_id = self.task_table.item(selected[0])["values"][0]

        update_task_status(task_id, status)

        self.refresh_tasks()

    def remove_task(self):

        selected = self.task_table.selection()

        if not selected:
            messagebox.showwarning("Warning", "Select a task first.")
            return

        task_id = self.task_table.item(selected[0])["values"][0]

        if messagebox.askyesno("Confirm", "Delete this task?"):
            delete_task(task_id)
            self.refresh_tasks()

    # ---------------- DAILY SCHEDULE ----------------

    def show_schedule(self):

        self.clear_page("Daily Schedule")

        tk.Label(
            self.page,
            text="Plan Your Day",
            font=("Segoe UI", 21, "bold"),
            bg=self.colors["background"],
            fg=self.colors["navy"]
        ).pack(anchor="w")

        tk.Label(
            self.page,
            text="Organize your activities and daily routine.",
            font=("Segoe UI", 10),
            bg=self.colors["background"],
            fg=self.colors["muted"]
        ).pack(anchor="w", pady=(4, 20))

        form = tk.Frame(self.page, bg="white")
        form.pack(fill="x", pady=8)

        tk.Label(form, text="Activity Name", bg="white").grid(
            row=0, column=0, padx=15, pady=(15, 5), sticky="w"
        )

        self.activity_entry = tk.Entry(
            form, width=23, font=("Segoe UI", 10), relief="solid", bd=1
        )
        self.activity_entry.grid(row=1, column=0, padx=15, pady=(0, 15))

        tk.Label(form, text="Time (HH:MM)", bg="white").grid(
            row=0, column=1, padx=10, pady=(15, 5), sticky="w"
        )

        self.time_entry = tk.Entry(
            form, width=15, font=("Segoe UI", 10), relief="solid", bd=1
        )
        self.time_entry.grid(row=1, column=1, padx=10, pady=(0, 15))

        tk.Label(form, text="Duration (Minutes)", bg="white").grid(
            row=0, column=2, padx=10, pady=(15, 5), sticky="w"
        )

        self.duration_entry = tk.Entry(
            form, width=15, font=("Segoe UI", 10), relief="solid", bd=1
        )
        self.duration_entry.grid(row=1, column=2, padx=10, pady=(0, 15))

        self.create_button(
            form,
            " + Add Activity ",
            self.add_new_schedule
        ).grid(row=1, column=3, padx=12, pady=(0, 15))

        table_frame = tk.Frame(self.page, bg="white")
        table_frame.pack(fill="both", expand=True, pady=15)

        self.schedule_table = self.create_table(
            table_frame,
            ("Activity", "Time", "Duration"),
            [250, 150, 180]
        )

        self.create_button(
            self.page,
            "Delete Selected Activity",
            self.remove_schedule,
            self.colors["red"]
        ).pack(anchor="e", pady=8)

        self.refresh_schedule()

    def add_new_schedule(self):

        title = self.activity_entry.get().strip()
        time = self.time_entry.get().strip()
        duration = self.duration_entry.get().strip()

        if not title or not time or not duration:
            messagebox.showwarning("Warning", "Fill all fields.")
            return

        try:
            hour, minute = map(int, time.split(":"))

            if not (0 <= hour <= 23 and 0 <= minute <= 59):
                raise ValueError

            duration = int(duration)

            if duration <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Use HH:MM format and a positive duration."
            )
            return

        add_schedule(title, time, duration)

        self.activity_entry.delete(0, tk.END)
        self.time_entry.delete(0, tk.END)
        self.duration_entry.delete(0, tk.END)

        self.refresh_schedule()

    def refresh_schedule(self):

        if not hasattr(self, "schedule_table"):
            return

        for item in self.schedule_table.get_children():
            self.schedule_table.delete(item)

        for item in load_schedule():
            self.schedule_table.insert(
                "",
                tk.END,
                values=(
                    item["title"],
                    item["time"],
                    str(item["duration"]) + " minutes"
                )
            )

    def remove_schedule(self):

        selected = self.schedule_table.selection()

        if not selected:
            messagebox.showwarning("Warning", "Select an activity first.")
            return

        index = self.schedule_table.index(selected[0])

        delete_schedule(index)
        self.refresh_schedule()

    # ---------------- REPORTS ----------------

    def show_reports(self):

        self.clear_page("Reports & Analytics")

        tk.Label(
            self.page,
            text="Productivity Reports",
            font=("Segoe UI", 21, "bold"),
            bg=self.colors["background"],
            fg=self.colors["navy"]
        ).pack(anchor="w")

        tk.Label(
            self.page,
            text="View your task statistics through charts.",
            font=("Segoe UI", 10),
            bg=self.colors["background"],
            fg=self.colors["muted"]
        ).pack(anchor="w", pady=(4, 25))

        total, completed, pending = get_task_summary()

        cards = tk.Frame(self.page, bg=self.colors["background"])
        cards.pack(fill="x")

        self.create_card(
            cards, "TOTAL TASKS", total, self.colors["blue"]
        ).pack(side="left", fill="both", expand=True, padx=(0, 12))

        self.create_card(
            cards, "COMPLETED", completed, self.colors["green"]
        ).pack(side="left", fill="both", expand=True, padx=(0, 12))

        self.create_card(
            cards, "PENDING", pending, "#E39A32"
        ).pack(side="left", fill="both", expand=True)

        report_box = tk.Frame(self.page, bg="white")
        report_box.pack(fill="both", expand=True, pady=25)

        tk.Label(
            report_box,
            text="Task Analytics",
            font=("Segoe UI", 16, "bold"),
            bg="white",
            fg=self.colors["navy"]
        ).pack(pady=(35, 10))

        tk.Label(
            report_box,
            text="Generate visual reports to understand your productivity.",
            font=("Segoe UI", 10),
            bg="white",
            fg=self.colors["muted"]
        ).pack(pady=8)

        self.create_button(
            report_box,
            "Generate Task Charts",
            self.generate_reports
        ).pack(pady=20)

        tk.Label(
            report_box,
            text="Charts will also be saved in the visualization folder.",
            font=("Segoe UI", 9),
            bg="white",
            fg=self.colors["muted"]
        ).pack(pady=5)

    def generate_reports(self):

        try:
            create_task_chart()
        except Exception as error:
            messagebox.showerror("Chart Error", str(error))


