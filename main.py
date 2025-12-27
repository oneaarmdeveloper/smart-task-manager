import customtkinter as ctk
from database import TaskDatabase
from ui_components import TaskCard, AddTaskDialog
from analytics import Analytics

class SmartTaskManager(ctk.CTk):
    """Main application window"""

    def __init__(self):
        super().__init__()

        # Window configuration
        self.title("Smart Task Manager Pro")
        self.geometry("1400x800")

        # Set theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # Initialize database and analytics
        self.db = TaskDatabase()
        self.analytics = Analytics()

        # Create UI
        self._create_layout()
        self._load_tasks()
        self._update_analytics()

    def _create_layout(self):
        """Create the main application layout"""
        # Configure grid
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar
        self._create_sidebar()

        # Main content area
        self._create_main_content()

        # Analytics panel
        self._create_analytics_panel()

    def _create_sidebar(self):
        """Create left sidebar with navigation"""
        sidebar = ctk.CTkFrame(self, width=250, corner_radius=0, fg_color="#1a1a1a")
        sidebar.grid(row=0, column=0, sticky="nsew")
        sidebar.grid_propagate(False)

        # Logo/Title
        title_frame = ctk.CTkFrame(sidebar, fg_color="#2b2b2b", corner_radius=10)
        title_frame.pack(fill="x", padx=15, pady=20)

        ctk.CTkLabel(
            title_frame,
            text="📋 Task Manager",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color="#3498db"
        ).pack(pady=20)

        # Add Task Button
        self.add_task_btn = ctk.CTkButton(
            sidebar,
            text="➕ Add New Task",
            command=self._show_add_task_dialog,
            height=50,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="#27ae60",
            hover_color="#2ecc71"
        )
        self.add_task_btn.pack(fill="x", padx=15, pady=10)

        # Filter Buttons
        ctk.CTkLabel(
            sidebar,
            text="Filter Tasks",
            font=ctk.CTkFont(size=14, weight="bold")
        ).pack(pady=(30, 10))

        self.filter_var = ctk.StringVar(value="All")

        filters = ["All", "Pending", "In Progress", "Completed"]
        for filter_name in filters:
            btn = ctk.CTkButton(
                sidebar,
                text=filter_name,
                command=lambda f=filter_name: self._filter_tasks(f),
                height=40,
                fg_color="#34495e" if filter_name != "All" else "#3498db",
                hover_color="#5d6d7e"
            )
            btn.pack(fill="x", padx=15, pady=5)

        # Stats at bottom
        stats_frame = ctk.CTkFrame(sidebar, fg_color="#2b2b2b", corner_radius=10)
        stats_frame.pack(side="bottom", fill="x", padx=15, pady=20)

        self.stats_label = ctk.CTkLabel(
            stats_frame,
            text="Total Tasks: 0\nCompleted: 0\nPending: 0",
            font=ctk.CTkFont(size=12),
            justify="left"
        )
        self.stats_label.pack(pady=15, padx=15)

    def _create_main_content(self):
        """Create main task list area"""
        main_frame = ctk.CTkFrame(self, fg_color="#0d0d0d", corner_radius=0)
        main_frame.grid(row=0, column=1, sticky="nsew", padx=0)
        main_frame.grid_rowconfigure(1, weight=1)
        main_frame.grid_columnconfigure(0, weight=1)

        # Header
        header = ctk.CTkFrame(main_frame, fg_color="#1a1a1a", height=80)
        header.grid(row=0, column=0, sticky="ew", padx=0, pady=0)
        header.grid_propagate(False)

        ctk.CTkLabel(
            header,
            text="📝 Your Tasks",
            font=ctk.CTkFont(size=28, weight="bold")
        ).pack(side="left", padx=30, pady=20)

        # Refresh button
        ctk.CTkButton(
            header,
            text="🔄 Refresh",
            command=self._refresh_all,
            width=100,
            height=35
        ).pack(side="right", padx=30)

        # Scrollable task container
        self.task_container = ctk.CTkScrollableFrame(
            main_frame,
            fg_color="transparent"
        )
        self.task_container.grid(row=1, column=0, sticky="nsew", padx=20, pady=20)
        self.task_container.grid_columnconfigure(0, weight=1)

    def _create_analytics_panel(self):
        """Create right analytics panel"""
        analytics_frame = ctk.CTkFrame(self, width=400, corner_radius=0, fg_color="#1a1a1a")
        analytics_frame.grid(row=0, column=2, sticky="nsew")
        analytics_frame.grid_propagate(False)
        analytics_frame.grid_rowconfigure((0, 1, 2), weight=1)

        # Title
        ctk.CTkLabel(
            analytics_frame,
            text="📊 Analytics Dashboard",
            font=ctk.CTkFont(size=20, weight="bold")
        ).pack(pady=20)

        # Chart containers
        self.status_chart_frame = ctk.CTkFrame(analytics_frame, fg_color="#2b2b2b", corner_radius=10)
        self.status_chart_frame.pack(fill="both", expand=True, padx=15, pady=10)

        self.priority_chart_frame = ctk.CTkFrame(analytics_frame, fg_color="#2b2b2b", corner_radius=10)
        self.priority_chart_frame.pack(fill="both", expand=True, padx=15, pady=10)

        self.category_chart_frame = ctk.CTkFrame(analytics_frame, fg_color="#2b2b2b", corner_radius=10)
        self.category_chart_frame.pack(fill="both", expand=True, padx=15, pady=10)

    def _load_tasks(self, filter_status=None):
        """Load and display tasks"""
        # Clear existing tasks
        for widget in self.task_container.winfo_children():
            widget.destroy()

        # Get tasks from database
        if filter_status and filter_status != "All":
            tasks = self.db.get_tasks_by_status(filter_status)
        else:
            tasks = self.db.get_all_tasks()

        # Display tasks
        if not tasks:
            ctk.CTkLabel(
                self.task_container,
                text="No tasks found. Click 'Add New Task' to get started! 🚀",
                font=ctk.CTkFont(size=16),
                text_color="#7f8c8d"
            ).grid(row=0, column=0, pady=100)
        else:
            for i, task in enumerate(tasks):
                card = TaskCard(
                    self.task_container,
                    task,
                    self._on_status_change,
                    self._on_delete_task
                )
                card.grid(row=i, column=0, sticky="ew", pady=10)

        # Update stats
        self._update_stats()

    def _show_add_task_dialog(self):
        """Show the add task dialog"""
        dialog = AddTaskDialog(self, self._on_save_task)

    def _on_save_task(self, title, description, priority, category, due_date, estimated_hours):
        """Handle saving a new task"""
        self.db.add_task(title, description, priority, category, due_date, estimated_hours)
        self._refresh_all()

    def _on_status_change(self, task_id, new_status):
        """Handle task status change"""
        self.db.update_task_status(task_id, new_status)
        self._refresh_all()

    def _on_delete_task(self, task_id):
        """Handle task deletion"""
        self.db.delete_task(task_id)
        self._refresh_all()

    def _filter_tasks(self, filter_status):
        """Filter tasks by status"""
        self.filter_var.set(filter_status)
        self._load_tasks(filter_status)

    def _update_stats(self):
        """Update statistics in sidebar"""
        all_tasks = self.db.get_all_tasks()
        total = len(all_tasks)
        completed = len([t for t in all_tasks if t[4] == 'Completed'])
        pending = len([t for t in all_tasks if t[4] == 'Pending'])

        self.stats_label.configure(
            text=f"Total Tasks: {total}\nCompleted: {completed}\nPending: {pending}"
        )

    def _update_analytics(self):
        """Update analytics charts"""
        data = self.db.get_analytics_data()

        self.analytics.create_status_chart(self.status_chart_frame, data['status'])
        self.analytics.create_priority_chart(self.priority_chart_frame, data['priority'])
        self.analytics.create_category_chart(self.category_chart_frame, data['category'])

    def _refresh_all(self):
        """Refresh tasks and analytics"""
        current_filter = self.filter_var.get()
        self._load_tasks(current_filter if current_filter != "All" else None)
        self._update_analytics()


if __name__ == "__main__":
    app = SmartTaskManager()
    app.mainloop()
