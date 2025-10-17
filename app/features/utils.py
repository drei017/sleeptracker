"""
Utility functions and classes for the Sleep Tracker application.
"""
from datetime import datetime, timedelta
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from PyQt6.QtWidgets import QDialog, QVBoxLayout, QPushButton, QHBoxLayout

from app.core.database import read_display_records


# ==================== HELPER FUNCTIONS ====================

def calculate_sleep_duration(sleep_time, wake_time):
    """
    Calculate sleep duration in hours between sleep time and wake time.

    Args:
        sleep_time (str): Sleep time in format "HH:MM AM/PM" or "HH:MM"
        wake_time (str): Wake time in format "HH:MM AM/PM" or "HH:MM"

    Returns:
        float: Duration in hours, or 0.0 if calculation fails
    """
    try:
        # Handle different time formats
        for fmt in ["%I:%M %p", "%H:%M", "%I:%M%p"]:
            try:
                sleep_dt = datetime.strptime(sleep_time.strip(), fmt)
                wake_dt = datetime.strptime(wake_time.strip(), fmt)
                break
            except ValueError:
                continue
        else:
            return 0.0

        # If wake time is earlier than sleep time, add a day
        if wake_dt.time() < sleep_dt.time():
            wake_dt = wake_dt + timedelta(days=1)

        duration = (wake_dt - sleep_dt).total_seconds() / 3600
        return duration
    except Exception as e:
        print(f"Error calculating duration: {e}")
        return 0.0


def get_sleep_data():
    """
    Fetch and process sleep data from database.

    Returns:
        tuple: (entry_ids, sleep_durations, qualities, dates) or (None, None, None, None)
    """
    records = read_display_records()

    if not records:
        return None, None, None, None

    entry_ids, sleep_durations, qualities, dates = [], [], [], []

    for record in records:
        id_val, date, sleep_time, wake_time, quality, mood, notes = record
        duration = calculate_sleep_duration(sleep_time, wake_time)
        if duration > 0:
            entry_ids.append(id_val)
            sleep_durations.append(duration)
            qualities.append(quality)
            dates.append(date)

    return entry_ids, sleep_durations, qualities, dates


# ==================== ANALYTICS DIALOG CLASS ====================

class SleepAnalytics(QDialog):
    """Standalone analytics window for Sleep Tracker application with visualizations"""

    # Stylesheet constants
    DIALOG_STYLESHEET = """
        QDialog {
            background-color: #1e1e2e;
        }
        QPushButton {
            background-color: rgba(30, 30, 46, 180);
            color: #89dceb;
            border: 2px solid #45475a;
            border-radius: 8px;
            padding: 10px;
            font-size: 14px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: rgba(69, 71, 90, 200);
            border: 2px solid #89dceb;
        }
        QLabel {
            color: #cdd6f4;
            font-size: 14px;
            font-weight: bold;
        }
    """

    # Color constants for charts
    COLORS = {
        'background': '#1e1e2e',
        'plot_bg': '#181825',
        'primary': '#89dceb',
        'secondary': '#f38ba8',
        'success': '#a6e3a1',
        'text': '#cdd6f4',
        'border': '#45475a',
        'blue': '#89b4fa',
    }

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Sleep Analytics")
        self.setGeometry(200, 200, 1200, 700)
        self.setStyleSheet(self.DIALOG_STYLESHEET)

        self._setup_ui()
        self.plot_sleep_trend()  # Show initial plot

    def _setup_ui(self):
        """Setup the user interface for analytics dialog"""
        layout = QVBoxLayout()

        # Create matplotlib figure with dark theme
        self.figure = Figure(figsize=(12, 6), facecolor=self.COLORS['background'])
        self.canvas = FigureCanvas(self.figure)
        layout.addWidget(self.canvas)

        # Button layout
        button_layout = QHBoxLayout()

        self.trend_btn = QPushButton("Sleep Duration Trend")
        self.trend_btn.clicked.connect(self.plot_sleep_trend)

        self.dashboard_btn = QPushButton("Full Dashboard")
        self.dashboard_btn.clicked.connect(self.plot_dashboard)

        self.close_btn = QPushButton("Close")
        self.close_btn.clicked.connect(self.close)

        button_layout.addWidget(self.trend_btn)
        button_layout.addWidget(self.dashboard_btn)
        button_layout.addStretch()
        button_layout.addWidget(self.close_btn)

        layout.addLayout(button_layout)
        self.setLayout(layout)

    def _style_axis(self, ax):
        """Apply consistent styling to matplotlib axis"""
        ax.set_facecolor(self.COLORS['plot_bg'])
        ax.tick_params(colors=self.COLORS['text'])
        for spine in ax.spines.values():
            spine.set_color(self.COLORS['border'])
        ax.grid(True, alpha=0.2, linestyle='--', color=self.COLORS['border'])

    def plot_sleep_trend(self):
        """Plot sleep duration trend over time with trend line"""
        self.figure.clear()

        entry_ids, sleep_durations, qualities, dates = get_sleep_data()

        ax = self.figure.add_subplot(111)
        self._style_axis(ax)

        if not entry_ids:
            ax.text(0.5, 0.5, 'No data available',
                    ha='center', va='center', fontsize=16, color=self.COLORS['text'])
            self.canvas.draw()
            return

        # Plot main line
        ax.plot(entry_ids, sleep_durations, marker='o', linewidth=2.5,
                markersize=8, color=self.COLORS['primary'],
                label='Sleep Duration', zorder=3)

        # Add trend line if enough data
        if len(entry_ids) > 1:
            z = np.polyfit(entry_ids, sleep_durations, 1)
            p = np.poly1d(z)
            ax.plot(entry_ids, p(entry_ids), "--", color=self.COLORS['secondary'],
                    alpha=0.8, linewidth=2, label='Trend Line', zorder=2)

        # Add average line
        avg_sleep = np.mean(sleep_durations)
        ax.axhline(y=avg_sleep, color=self.COLORS['success'], linestyle=':',
                   linewidth=2.5, label=f'Average: {avg_sleep:.1f}h', zorder=1)

        # Labels and title
        ax.set_xlabel('Entry Number', fontsize=12, fontweight='bold',
                      color=self.COLORS['text'])
        ax.set_ylabel('Sleep Duration (hours)', fontsize=12, fontweight='bold',
                      color=self.COLORS['text'])
        ax.set_title('Sleep Duration Fluctuation Over Time',
                     fontsize=14, fontweight='bold', color=self.COLORS['primary'], pad=20)

        # Legend
        ax.legend(loc='best', fontsize=10, facecolor='#313244',
                  edgecolor=self.COLORS['border'], labelcolor=self.COLORS['text'])

        # Annotate data points
        for x, y in zip(entry_ids, sleep_durations):
            ax.annotate(f'{y:.1f}h', (x, y), textcoords="offset points",
                        xytext=(0, 10), ha='center', fontsize=9,
                        color=self.COLORS['text'], weight='bold')

        self.figure.tight_layout()
        self.canvas.draw()

    def plot_dashboard(self):
        """Display comprehensive overview dashboard with multiple charts"""
        self.figure.clear()
        entry_ids, sleep_durations, qualities, dates = get_sleep_data()

        if not entry_ids:
            ax = self.figure.add_subplot(111)
            ax.text(0.5, 0.5, 'No data available',
                    ha='center', va='center', fontsize=16, color=self.COLORS['text'])
            ax.set_facecolor(self.COLORS['background'])
            self.canvas.draw()
            return

        avg_sleep = np.mean(sleep_durations)
        avg_quality = np.mean(qualities)

        # Create 2x2 subplot grid
        gs = self.figure.add_gridspec(2, 2)
        self.figure.set_facecolor(self.COLORS['background'])

        # Chart 1: Sleep Duration Histogram
        ax1 = self.figure.add_subplot(gs[0, 0])
        ax1.hist(sleep_durations, bins=6, color=self.COLORS['primary'],
                 alpha=0.8, edgecolor=self.COLORS['border'])
        ax1.set_title('Sleep Duration Distribution', color=self.COLORS['primary'],
                      fontweight='bold')
        ax1.set_xlabel('Hours', color=self.COLORS['text'])
        ax1.set_ylabel('Frequency', color=self.COLORS['text'])
        self._style_axis(ax1)

        # Chart 2: Quality Pie Chart
        ax2 = self.figure.add_subplot(gs[0, 1])
        unique, counts = np.unique(qualities, return_counts=True)
        colors = plt.cm.magma(np.linspace(0.2, 0.8, len(unique)))
        ax2.pie(counts, labels=[f'Q{int(u)}' for u in unique],
                autopct='%1.1f%%', startangle=140, colors=colors,
                textprops={'color': self.COLORS['text']})
        ax2.set_title('Sleep Quality Breakdown', color=self.COLORS['primary'],
                      fontweight='bold')

        # Chart 3: Average Metrics Bar Chart
        ax3 = self.figure.add_subplot(gs[1, :])
        metrics = ['Avg Sleep (h)', 'Avg Quality (/10)']
        values = [avg_sleep, avg_quality]
        bars = ax3.bar(metrics, values,
                       color=[self.COLORS['blue'], self.COLORS['success']],
                       width=0.4)
        ax3.bar_label(bars, fmt='%.2f', label_type='edge',
                      color=self.COLORS['text'], fontsize=11, fontweight='bold')
        ax3.set_ylim(0, max(values) + 2)
        ax3.set_title('Key Sleep Metrics', color=self.COLORS['primary'],
                      fontweight='bold')
        self._style_axis(ax3)

        self.figure.tight_layout(pad=3)
        self.canvas.draw()