"""
Sleep Tracker Application - Entry Point
"""
import sys
from PyQt6.QtWidgets import QApplication
from app.features.gui import SleepTrackerApp


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = SleepTrackerApp()
    win.show()
    sys.exit(app.exec())