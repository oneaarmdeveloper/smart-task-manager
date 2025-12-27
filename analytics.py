import matplotlib
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class Analytics:
    """Generates and embeds Matplotlib charts for task analytics in a Tkinter UI."""

    def __init__(self):
        plt.style.use('dark_background')

    def create_status_chart(self, parent_frame, data):
        """Create a pie chart showing task distribution by status."""
        for widget in parent_frame.winfo_children():
            widget.destroy()

        if not data or sum(data.values()) == 0:
            return self._create_empty_chart(parent_frame, "No tasks yet")

        fig, ax = plt.subplots(figsize=(5, 4), facecolor='#2b2b2b')

        colors = {
            'Pending': '#ff6b6b',
            'In progress': '#ffd93d',
            'Completed': '#6bcf7f',
        }

        labels = list(data.keys())
        sizes = list(data.values())
        chart_colors = [colors.get(label, '#95a5a6') for label in labels]

        wedges, texts, autotexts = ax.pie(
            sizes,
            labels=labels,
            colors=chart_colors,
            autopct='%1.1f%%',
            startangle=90,
            textprops={'color': 'white', 'fontsize': 10}
        )

        ax.set_title('Tasks by Status', color='white', fontsize=12, pad=20)

        canvas = FigureCanvasTkAgg(fig, parent_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True)
        return canvas

    def create_priority_chart(self, parent_frame, data):
        """Create a bar chart showing task count by priority."""
        for widget in parent_frame.winfo_children():
            widget.destroy()

        if not data or sum(data.values()) == 0:
            return self._create_empty_chart(parent_frame, "No tasks yet")

        fig, ax = plt.subplots(figsize=(5, 4), facecolor='#2b2b2b')

        colors_map = {
            'High': '#e74c3c',
            'Medium': '#f39c12',
            'Low': '#3498db'
        }

        priorities = ['High', 'Medium', 'Low']
        values = [data.get(p, 0) for p in priorities]
        bar_colors = [colors_map[p] for p in priorities]

        bars = ax.bar(priorities, values, color=bar_colors, alpha=0.8)

        for bar in bars:
            height = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height,
                f'{int(height)}',
                ha='center', va='bottom',
                color='white', fontsize=10
            )

        ax.set_title('Tasks by Priority', color='white', fontsize=12, pad=20)
        ax.set_ylabel('Number of Tasks', color='white')
        ax.tick_params(colors='white')

        canvas = FigureCanvasTkAgg(fig, parent_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True)
        return canvas

    def create_category_chart(self, parent_frame, data):
        """Create a horizontal bar chart for top task categories."""
        for widget in parent_frame.winfo_children():
            widget.destroy()

        if not data or sum(data.values()) == 0:
            return self._create_empty_chart(parent_frame, "No categories yet")

        fig, ax = plt.subplots(figsize=(5, 4), facecolor='#2b2b2b')

        # Show top 5 categories
        categories = list(data.keys())[:5]
        values = [data[cat] for cat in categories]

        colors = ['#9b59b6', '#3498db', '#1abc9c', '#f39c12', '#e74c3c'][:len(categories)]

        bars = ax.barh(categories, values, color=colors, alpha=0.8)

        for bar in bars:
            width = bar.get_width()
            ax.text(
                width,
                bar.get_y() + bar.get_height() / 2,
                f'{int(width)}',
                ha='left', va='center',
                color='white', fontsize=10,
                transform=ax.get_yaxis_transform()
            )

        ax.set_title('Top Categories', color='white', fontsize=12, pad=20)
        ax.set_xlabel('Number of Tasks', color='white')
        ax.tick_params(colors='white')

        canvas = FigureCanvasTkAgg(fig, parent_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True)
        return canvas

    def _create_empty_chart(self, parent_frame, message):
        """Display a placeholder message when no data is available."""
        fig, ax = plt.subplots(figsize=(5, 4), facecolor='#2b2b2b')
        ax.text(
            0.5, 0.5, message,
            ha='center', va='center',
            color='#7f8c8d', fontsize=14
        )
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis('off')

        canvas = FigureCanvasTkAgg(fig, parent_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True)
        return canvas