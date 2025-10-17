"""
Stylesheet definitions and UI constants for the Sleep Tracker application.
"""
import os

# Get the absolute path to the assets directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ASSETS_DIR = os.path.join(BASE_DIR, 'assets')

# Convert to forward slashes for Qt (works on all platforms)
BACKGROUND_IMAGE_PATH = os.path.join(ASSETS_DIR, 'nightwalllpaper.jpg').replace('\\', '/')
TABLE_BG_PATH = os.path.join(ASSETS_DIR, 'tablebg2.jpg').replace('\\', '/')

MAIN_STYLESHEET = f"""
    QMainWindow {{
        background-image: url('{BACKGROUND_IMAGE_PATH}');
        background-position: center;
        background-repeat: no-repeat;
    }}

    QWidget#centralwidget {{
        background: transparent;
    }}

    QPushButton {{
        background-color: rgba(30, 30, 46, 180);
        color: #89dceb;
        border: 2px solid #45475a;
        border-radius: 8px;
        padding: 10px;
        font-size: 14px;
        font-weight: bold;
    }}

    QPushButton:hover {{
        background-color: rgba(69, 71, 90, 200);
        border: 2px solid #89dceb;
    }}

    QPushButton:pressed {{
        background-color: rgba(49, 50, 68, 220);
    }}

    QPushButton#actionBtn {{
        padding: 3px;
        min-width: 28px;
        max-width: 28px;
        min-height: 28px;
        max-height: 28px;
        border-radius: 4px;
        font-size: 12px;
    }}

    QLabel {{
        color: #89dceb;
        font-size: 13px;
        font-weight: bold;
        padding: 5px;
        background: transparent;
    }}

    QLineEdit {{
        background-color: rgba(30, 30, 46, 200);
        color: #cdd6f4;
        border: 2px solid #45475a;
        border-radius: 8px;
        padding: 10px;
        font-size: 13px;
    }}

    QLineEdit:focus {{
        border: 2px solid #89dceb;
        background-color: rgba(30, 30, 46, 230);
    }}

    QComboBox {{
        background-color: rgba(30, 30, 46, 200);
        color: #cdd6f4;
        border: 2px solid #45475a;
        border-radius: 8px;
        padding: 10px;
        font-size: 13px;
    }}

    QComboBox:hover {{
        border: 2px solid #89dceb;
    }}

    QComboBox::drop-down {{
        border: none;
    }}

    QComboBox QAbstractItemView {{
        background-color: rgba(30, 30, 46, 240);
        color: #cdd6f4;
        selection-background-color: #89dceb;
        selection-color: #1e1e2e;
    }}

    QSlider::groove:horizontal {{
        background: rgba(30, 30, 46, 200);
        height: 10px;
        border-radius: 5px;
        border: 2px solid #45475a;
    }}

    QSlider::handle:horizontal {{
        background: #89dceb;
        width: 20px;
        height: 20px;
        margin: -7px 0;
        border-radius: 10px;
        border: 2px solid #45475a;
    }}

    QSlider::handle:horizontal:hover {{
        background: #b4befe;
        border: 2px solid #89dceb;
    }}

    QTableWidget {{
        background-image: url('{TABLE_BG_PATH}');
        background-repeat: no-repeat;
        background-position: center;
        background-attachment: fixed;
        background-origin: content;
        background-clip: border;
        background-size: cover; 
        border: none;
        gridline-color: rgba(255, 255, 255, 30);
        color: #cdd6f4;
        font-size: 13px;
    }}

    QTableWidget::item {{
        background-color: rgba(24, 24, 37, 150); 
        padding: 5px;
    }}

    QTableWidget::item:selected {{
        background-color: #89dceb;
        color: #1e1e2e;
    }}

    QHeaderView::section {{
        background-color: rgba(49, 50, 68, 240);
        color: #89dceb;
        padding: 8px;
        border: none;
        font-weight: bold;
        font-size: 13px;
    }}

    QScrollBar:vertical {{
        background: rgba(24, 24, 37, 180);
        width: 12px;
        border-radius: 6px;
    }}

    QScrollBar::handle:vertical {{
        background: rgba(69, 71, 90, 200);
        border-radius: 6px;
    }}

    QScrollBar::handle:vertical:hover {{
        background: rgba(88, 91, 112, 220);
    }}

    QScrollBar:horizontal {{
        background: rgba(24, 24, 37, 180);
        height: 12px;
        border-radius: 6px;
    }}

    QScrollBar::handle:horizontal {{
        background: rgba(69, 71, 90, 200);
        border-radius: 6px;
    }}

    QScrollBar::handle:horizontal:hover {{
        background: rgba(88, 91, 112, 220);
    }}
"""

ACTION_HEADER_STYLESHEET = """
    QLabel {
        background-color: rgba(49, 50, 68, 240);
        color: #89dceb;
        padding: 10px 8px;
        font-weight: bold;
        font-size: 13px;
        border: 2px solid #45475a;
        border-radius: 8px;
        margin-bottom: 2px;
    }
"""

MESSAGE_BOX_STYLESHEET = """
    QMessageBox {
        background-color: rgba(30, 30, 46, 240);
    }
    QMessageBox QLabel {
        color: #cdd6f4;
        font-size: 13px;
        padding: 10px;
    }
    QPushButton {
        background-color: rgba(49, 50, 68, 200);
        color: #89dceb;
        border: 2px solid #45475a;
        border-radius: 5px;
        padding: 8px 20px;
        font-size: 13px;
        font-weight: bold;
        min-width: 80px;
    }
    QPushButton:hover {
        background-color: rgba(69, 71, 90, 220);
        border: 2px solid #89dceb;
    }
    QPushButton:pressed {
        background-color: rgba(49, 50, 68, 240);
    }
"""

# UI Constants
TABLE_COLUMN_WIDTHS = {
    'id': 50,
    'duration': 80,
    'quality': 70
}

TABLE_HEADERS = ["ID", "Date", "Sleep Time", "Wake Time", "Duration", "Quality", "Mood", "Notes"]

ACTION_WIDGET_HEIGHT = 40
ACTION_HEADER_HEIGHT = 35
TABLE_ROW_HEIGHT = 40

# Input placeholders
PLACEHOLDER_DATE = "e.g., 2025-10-09"
PLACEHOLDER_SLEEP_TIME = "e.g., 10:30 PM"
PLACEHOLDER_WAKE_TIME = "e.g., 6:30 AM"
PLACEHOLDER_NOTES = "Optional notes"

# ComboBox options
MOOD_OPTIONS = ["Energized", "Moderate", "Lethargic"]

# Quality slider settings
QUALITY_MIN = 1
QUALITY_MAX = 10
QUALITY_DEFAULT = 5