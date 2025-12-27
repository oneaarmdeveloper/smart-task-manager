import customtkinter as ctk
from datetime import datetime

class TaskCard(ctk.CTkFrame):
    """A beautiful card widget to display a task"""

    def __init__(self, parent, task_data, on_status_change, on_delete):
        super().__init__(parent, corner_radius=10, fg_color="#1e1e1e")

        self.task_data = task_data
        self.on_status_change = on_status_change
        self.on_delete = on_delete

        self._create_card()

    def _create_card(self):
        """Build the task card UI"""
        # Unpack task data
        task_id, title, desc, priority, status, category, created, due, completed, est_hours, actual_hours = self.task_data

        # Priority color coding
        priority_colors = {
            'High': '#e74c3c',
            'Medium': '#f39c12',
            'Low': '#3498db'
        }

        # Main container
        self.grid_columnconfigure(0, weight=1)

        # Header with title and priority badge
        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.grid(row=0, column=0, sticky="ew", padx=15, pady=(15, 5))
        header_frame.grid_columnconfigure(0, weight=1)

        # Title
        title_label = ctk.CTkLabel(
            header_frame,
            text=title,
            font=ctk.CTkFont(size=16, weight="bold"),
            anchor="w"
        )
        title_label.grid(row=0, column=0, sticky="w")

        # Priority badge
        priority_badge = ctk.CTkLabel(
            header_frame,
            text=priority,
            font=ctk.CTkFont(size=11, weight="bold"),
            fg_color=priority_colors.get(priority, '#95a5a6'),
            corner_radius=5,
            padx=10,
            pady=3
        )
        priority_badge.grid(row=0, column=1, padx=5)

        # Category badge
        if category:
            category_badge = ctk.CTkLabel(
                header_frame,
                text=category,
                font=ctk.CTkFont(size=11),
                fg_color="#34495e",
                corner_radius=5,
                padx=10,
                pady=3
            )
            category_badge.grid(row=0, column=2, padx=5)

        # Description
        if desc:
            desc_label = ctk.CTkLabel(
                self,
                text=desc[:100] + "..." if len(desc) > 100 else desc,
                font=ctk.CTkFont(size=12),
                text_color="#b0b0b0",
                anchor="w",
                justify="left"
            )
            desc_label.grid(row=1, column=0, sticky="ew", padx=15, pady=5)

        # Info row (dates, hours)
        info_frame = ctk.CTkFrame(self, fg_color="transparent")
        info_frame.grid(row=2, column=0, sticky="ew", padx=15, pady=5)

        # Created date
        created_date = datetime.fromisoformat(created).strftime("%b %d, %Y")
        ctk.CTkLabel(
            info_frame,
            text=f"📅 Created: {created_date}",
            font=ctk.CTkFont(size=10),
            text_color="#7f8c8d"
        ).pack(side="left", padx=(0, 15))

        # Due date
        if due:
            due_date = datetime.fromisoformat(due).strftime("%b %d, %Y")
            ctk.CTkLabel(
                info_frame,
                text=f"⏰ Due: {due_date}",
                font=ctk.CTkFont(size=10),
                text_color="#e67e22"
            ).pack(side="left", padx=(0, 15))

        # Action buttons
        button_frame = ctk.CTkFrame(self, fg_color="transparent")
        button_frame.grid(row=3, column=0, sticky="ew", padx=15, pady=(5, 15))

        # Status dropdown
        status_var = ctk.StringVar(value=status)
        status_menu = ctk.CTkOptionMenu(
            button_frame,
            values=["Pending", "In Progress", "Completed"],
            variable=status_var,
            command=lambda val: self.on_status_change(task_id, val),
            width=130,
            height=30,
            font=ctk.CTkFont(size=11)
        )
        status_menu.pack(side="left", padx=(0, 10))

        # Delete button
        delete_btn = ctk.CTkButton(
            button_frame,
            text="🗑️ Delete",
            command=lambda: self.on_delete(task_id),
            width=100,
            height=30,
            fg_color="#c0392b",
            hover_color="#e74c3c",
            font=ctk.CTkFont(size=11)
        )
        delete_btn.pack(side="right")


class AddTaskDialog(ctk.CTkToplevel):
    """Dialog window for adding new tasks"""

    def __init__(self, parent, on_save):
        super().__init__(parent)

        self.on_save = on_save

        # Window settings
        self.title("Add New Task")
        self.geometry("500x600")
        self.resizable(False, False)

        # Make it modal
        self.transient(parent)
        self.grab_set()

        self._create_form()

    def _create_form(self):
        """Create the task input form"""
        # Main container
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.pack(fill="both", expand=True, padx=20, pady=20)

        # Title
        ctk.CTkLabel(
            container,
            text="Create New Task",
            font=ctk.CTkFont(size=20, weight="bold")
        ).pack(pady=(0, 20))

        # Task Title
        ctk.CTkLabel(container, text="Task Title *", anchor="w").pack(fill="x", pady=(10, 5))
        self.title_entry = ctk.CTkEntry(container, placeholder_text="Enter task title", height=40)
        self.title_entry.pack(fill="x")

        # Description
        ctk.CTkLabel(container, text="Description", anchor="w").pack(fill="x", pady=(15, 5))
        self.desc_text = ctk.CTkTextbox(container, height=100)
        self.desc_text.pack(fill="x")

        # Priority
        ctk.CTkLabel(container, text="Priority *", anchor="w").pack(fill="x", pady=(15, 5))
        self.priority_var = ctk.StringVar(value="Medium")
        priority_frame = ctk.CTkFrame(container, fg_color="transparent")
        priority_frame.pack(fill="x")

        for priority in ["Low", "Medium", "High"]:
            ctk.CTkRadioButton(
                priority_frame,
                text=priority,
                variable=self.priority_var,
                value=priority
            ).pack(side="left", padx=10)

        # Category
        ctk.CTkLabel(container, text="Category", anchor="w").pack(fill="x", pady=(15, 5))
        self.category_entry = ctk.CTkEntry(container, placeholder_text="e.g., Work, Personal, Study", height=40)
        self.category_entry.pack(fill="x")

        # Estimated Hours
        ctk.CTkLabel(container, text="Estimated Hours", anchor="w").pack(fill="x", pady=(15, 5))
        self.hours_entry = ctk.CTkEntry(container, placeholder_text="e.g., 2.5", height=40)
        self.hours_entry.pack(fill="x")

        # Buttons
        button_frame = ctk.CTkFrame(container, fg_color="transparent")
        button_frame.pack(fill="x", pady=(30, 0))

        ctk.CTkButton(
            button_frame,
            text="Cancel",
            command=self.destroy,
            fg_color="#95a5a6",
            hover_color="#7f8c8d",
            height=40
        ).pack(side="left", fill="x", expand=True, padx=(0, 10))

        ctk.CTkButton(
            button_frame,
            text="Create Task",
            command=self._save_task,
            height=40,
            fg_color="#27ae60",
            hover_color="#2ecc71"
        ).pack(side="right", fill="x", expand=True)

    def _save_task(self):
        """Validate and save the task"""
        title = self.title_entry.get().strip()

        if not title:
            # Show error
            error_label = ctk.CTkLabel(
                self,
                text="⚠️ Task title is required!",
                text_color="#e74c3c",
                font=ctk.CTkFont(size=12, weight="bold")
            )
            error_label.place(x=20, y=self.winfo_height() - 60)
            self.after(3000, error_label.destroy)
            return

        description = self.desc_text.get("1.0", "end-1c").strip()
        priority = self.priority_var.get()
        category = self.category_entry.get().strip()

        # Get estimated hours
        estimated_hours = None
        hours_text = self.hours_entry.get().strip()
        if hours_text:
            try:
                estimated_hours = float(hours_text)
            except ValueError:
                pass

        # Call the save callback
        self.on_save(title, description, priority, category, None, estimated_hours)
        self.destroy()
