import sqlite3
from datetime import datetime
import json


class TaskDatabase:
    """Handles all database operations for the task manager."""

    def __init__(self, db_name="tasks.db"):
        """Initialize database connection and create tables."""
        self.db_name = db_name
        self.create_tables()

    def create_tables(self):
        """Create the tasks table if it doesn't exist."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT,
                    priority TEXT NOT NULL,
                    category TEXT,
                    status TEXT NOT NULL DEFAULT 'pending',
                    created_date TEXT NOT NULL,
                    due_date TEXT,
                    completed_date TEXT,
                    estimated_hours REAL,
                    actual_hours REAL
                )
            ''')
            conn.commit()

    def add_task(self, title, description, priority, category, due_date=None, estimated_hours=None):
        """Add a new task to the database."""
        created_date = datetime.now().isoformat()
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO tasks
                (title, description, priority, category, created_date, due_date, estimated_hours)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (title, description, priority, category, created_date, due_date, estimated_hours))
            conn.commit()
            return cursor.lastrowid

    def get_all_tasks(self):
        """Retrieve all tasks, ordered by creation date (newest first)."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM tasks ORDER BY created_date DESC')
            return cursor.fetchall()

    def update_task_status(self, task_id, status):
        """Update the status of a task; set completed_date if marked 'completed'."""
        completed_date = datetime.now().isoformat() if status.lower() == 'completed' else None
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE tasks
                SET status = ?, completed_date = ?
                WHERE id = ?
            ''', (status, completed_date, task_id))
            conn.commit()

    def delete_task(self, task_id):
        """Delete a task by its ID."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
            conn.commit()

    def get_tasks_by_status(self, status):
        """Retrieve all tasks with a given status."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM tasks WHERE status = ?', (status,))
            return cursor.fetchall()

    def get_analytics_data(self):
        """Fetch aggregated analytics data for dashboard/reporting."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()

            # Total tasks by status
            cursor.execute('''
                SELECT status, COUNT(*)
                FROM tasks
                GROUP BY status
            ''')
            status_counts = dict(cursor.fetchall())

            # Tasks by priority
            cursor.execute('''
                SELECT priority, COUNT(*)
                FROM tasks
                GROUP BY priority
            ''')
            priority_counts = dict(cursor.fetchall())

            # Tasks by category (excluding NULL)
            cursor.execute('''
                SELECT category, COUNT(*)
                FROM tasks
                WHERE category IS NOT NULL
                GROUP BY category
            ''')
            category_counts = dict(cursor.fetchall())

        return {
            'status': status_counts,
            'priority': priority_counts,
            'category': category_counts
        }