"""
Sleep Tracker Application - GUI Components
"""
from PyQt6.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton, QSlider, QComboBox,
    QMainWindow, QVBoxLayout, QHBoxLayout, QTableWidget,
    QTableWidgetItem, QMessageBox, QHeaderView
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon

# Updated imports with correct paths
from app.core.database import create_add_record, read_display_records, update_record, delete_record, find
from app.features.utils import SleepAnalytics, calculate_sleep_duration
from app.features.styles import (
    MAIN_STYLESHEET, ACTION_HEADER_STYLESHEET, MESSAGE_BOX_STYLESHEET,
    TABLE_COLUMN_WIDTHS, TABLE_HEADERS, ACTION_WIDGET_HEIGHT,
    ACTION_HEADER_HEIGHT, TABLE_ROW_HEIGHT, PLACEHOLDER_DATE,
    PLACEHOLDER_SLEEP_TIME, PLACEHOLDER_WAKE_TIME, PLACEHOLDER_NOTES,
    MOOD_OPTIONS, QUALITY_MIN, QUALITY_MAX, QUALITY_DEFAULT
)
from app.core.validator import validate_sleep_entry

class SleepTrackerApp(QMainWindow):
    """Main application window for Sleep Tracker"""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sleep Tracker")
        self.setGeometry(200, 200, 1400, 700)
        self.setStyleSheet(MAIN_STYLESHEET)

        self._setup_ui()
        self.load_data()

    def _setup_ui(self):
        """Setup the main user interface"""
        layout = QHBoxLayout()
        self.control_layout = QVBoxLayout()

        # Create container for table and action buttons side by side
        table_container = QHBoxLayout()
        table_layout = QVBoxLayout()
        self.action_buttons_layout = QVBoxLayout()

        # Create table
        self.table = QTableWidget()
        table_layout.addWidget(self.table)

        # Create action header
        action_header = QLabel("Action")
        action_header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        action_header.setFixedHeight(ACTION_HEADER_HEIGHT)
        action_header.setStyleSheet(ACTION_HEADER_STYLESHEET)
        self.action_buttons_layout.addWidget(action_header)

        # Add spacer
        self.action_buttons_layout.addSpacing(5)

        # Button section widget
        self.button_section = QWidget()
        button_layout = QVBoxLayout()
        self.button_section.setLayout(button_layout)

        button_layout.addStretch()

        self.addBtn = QPushButton("Add Entry")
        self.refreshBtn = QPushButton("Refresh Records")
        self.analyticsBtn = QPushButton("View Analytics")

        button_layout.addWidget(self.addBtn)
        button_layout.addWidget(self.refreshBtn)
        button_layout.addWidget(self.analyticsBtn)

        button_layout.addStretch()

        self.control_layout.addWidget(self.button_section)

        # Input section widget
        self.input_section = QWidget()
        self.input_layout = QVBoxLayout()
        self.input_section.setLayout(self.input_layout)
        self.input_section.hide()
        self.control_layout.addWidget(self.input_section)

        # Combine table and action buttons
        table_container.addLayout(table_layout, 5)
        table_container.addLayout(self.action_buttons_layout, 1)

        layout.addLayout(self.control_layout, 1)
        layout.addLayout(table_container, 4)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

        # Connect signals
        self.refreshBtn.clicked.connect(self.load_data)
        self.addBtn.clicked.connect(self.show_add_section)
        self.analyticsBtn.clicked.connect(self.show_analytics)

    def load_data(self):
        """Load and display records from database"""
        rows = read_display_records()

        # Clear existing table
        self.table.setRowCount(0)
        self.table.setRowCount(len(rows))
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels(TABLE_HEADERS)
        self.table.verticalHeader().setVisible(False)

        # Store row widgets for action buttons
        self.row_action_widgets = []

        for i, row in enumerate(rows):
            record_id = row[0]

            # Add first 4 columns (ID, Date, Sleep Time, Wake Time)
            for j in range(4):
                item = QTableWidgetItem(str(row[j]))
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(i, j, item)

            # Calculate and add sleep duration
            duration = calculate_sleep_duration(row[2], row[3])
            duration_item = QTableWidgetItem(f"{duration:.1f}h")
            duration_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.table.setItem(i, 4, duration_item)

            # Add remaining columns (Quality, Mood, Notes)
            for j in range(4, 7):
                item = QTableWidgetItem(str(row[j]))
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(i, j + 1, item)

            # Create action buttons for this row
            action_widget = self._create_action_buttons(record_id)
            self.row_action_widgets.append(action_widget)

        # Configure table headers and columns
        self._configure_table_headers()

        # Set uniform row height
        self.table.verticalHeader().setDefaultSectionSize(TABLE_ROW_HEIGHT)

        # Display action buttons
        self._display_action_buttons()

    def _create_action_buttons(self, record_id):
        """Create action buttons widget for a table row"""
        action_widget = QWidget()
        action_widget.setFixedHeight(ACTION_WIDGET_HEIGHT)
        action_layout = QHBoxLayout(action_widget)
        action_layout.setContentsMargins(4, 5, 4, 5)
        action_layout.setSpacing(8)
        action_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Update button
        update_btn = QPushButton("✏️")
        update_btn.setObjectName("actionBtn")
        update_btn.setToolTip(f"Update Record ID: {record_id}")
        update_btn.clicked.connect(
            lambda checked, rid=record_id: self.show_update_section_for_record(rid)
        )

        # Delete button
        delete_btn = QPushButton("🗑️")
        delete_btn.setObjectName("actionBtn")
        delete_btn.setToolTip(f"Delete Record ID: {record_id}")
        delete_btn.clicked.connect(
            lambda checked, rid=record_id: self.delete_entry_direct(rid)
        )

        action_layout.addWidget(update_btn)
        action_layout.addWidget(delete_btn)

        return action_widget

    def _configure_table_headers(self):
        """Configure table column widths and resize modes"""
        header = self.table.horizontalHeader()

        # ID column
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)
        self.table.setColumnWidth(0, TABLE_COLUMN_WIDTHS['id'])

        # Date, Sleep Time, Wake Time columns
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)

        # Duration column
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.Fixed)
        self.table.setColumnWidth(4, TABLE_COLUMN_WIDTHS['duration'])

        # Quality column
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.Fixed)
        self.table.setColumnWidth(5, TABLE_COLUMN_WIDTHS['quality'])

        # Mood and Notes columns
        header.setSectionResizeMode(6, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(7, QHeaderView.ResizeMode.Stretch)

    def _display_action_buttons(self):
        """Display action buttons aligned with table rows"""
        # Clear existing action buttons (except header and spacer)
        while self.action_buttons_layout.count() > 2:
            item = self.action_buttons_layout.takeAt(2)
            if item.widget():
                item.widget().deleteLater()

        # Configure spacing
        self.action_buttons_layout.setSpacing(1)
        self.action_buttons_layout.setContentsMargins(0, 0, 0, 0)

        # Add action buttons for each row
        for action_widget in self.row_action_widgets:
            self.action_buttons_layout.addWidget(action_widget)

        # Add stretch to push buttons to top
        self.action_buttons_layout.addStretch()

    def clear_input_section(self):
        """Clear all widgets from input section"""
        while self.input_layout.count():
            item = self.input_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
            elif item.layout():
                while item.layout().count():
                    nested_item = item.layout().takeAt(0)
                    if nested_item.widget():
                        nested_item.widget().deleteLater()
                item.layout().deleteLater()

    def show_add_section(self):
        """Display the add entry form"""
        self.button_section.hide()
        self.clear_input_section()

        # Date input
        self.input_layout.addWidget(QLabel("Date (YYYY-MM-DD):"))
        self.date_input = QLineEdit()
        self.date_input.setPlaceholderText(PLACEHOLDER_DATE)
        self.input_layout.addWidget(self.date_input)

        # Sleep time input
        self.input_layout.addWidget(QLabel("Sleep Time:"))
        self.sleep_input = QLineEdit()
        self.sleep_input.setPlaceholderText(PLACEHOLDER_SLEEP_TIME)
        self.input_layout.addWidget(self.sleep_input)

        # Wake time input
        self.input_layout.addWidget(QLabel("Wake Time:"))
        self.wake_input = QLineEdit()
        self.wake_input.setPlaceholderText(PLACEHOLDER_WAKE_TIME)
        self.input_layout.addWidget(self.wake_input)

        # Quality slider
        self.input_layout.addWidget(QLabel("Sleep Quality (1-10):"))
        slider_layout = QHBoxLayout()
        self.quality_input = QSlider(Qt.Orientation.Horizontal)
        self.quality_input.setMinimum(QUALITY_MIN)
        self.quality_input.setMaximum(QUALITY_MAX)
        self.quality_input.setValue(QUALITY_DEFAULT)

        self.quality_value_label = QLabel(str(QUALITY_DEFAULT))
        self.quality_input.valueChanged.connect(self.update_quality_label)

        slider_layout.addWidget(self.quality_input)
        slider_layout.addWidget(self.quality_value_label)
        self.input_layout.addLayout(slider_layout)

        # Mood selection
        self.input_layout.addWidget(QLabel("Mood/Energy:"))
        self.mood_input = QComboBox()
        self.mood_input.addItems(MOOD_OPTIONS)
        self.input_layout.addWidget(self.mood_input)

        # Notes input
        self.input_layout.addWidget(QLabel("Notes:"))
        self.notes_input = QLineEdit()
        self.notes_input.setPlaceholderText(PLACEHOLDER_NOTES)
        self.input_layout.addWidget(self.notes_input)

        # Action buttons
        submit_btn = QPushButton("Save Entry")
        submit_btn.clicked.connect(self.add_entry)
        self.input_layout.addWidget(submit_btn)

        cancel_btn = QPushButton("Cancel")
        cancel_btn.clicked.connect(self.show_buttons)
        self.input_layout.addWidget(cancel_btn)

        self.input_section.show()

    def show_update_section_for_record(self, record_id):
        """Display the update form for a specific record"""
        self.button_section.hide()
        self.clear_input_section()

        try:
            print(f"Looking for record_id: {record_id}, type: {type(record_id)}")
            record = find(record_id)
            print(f"Found record: {record}")

            if not record:
                QMessageBox.warning(self, "Error", f"Record with ID {record_id} not found.")
                self.show_buttons()
                return

            # Display record ID
            self.input_layout.addWidget(QLabel(f"Updating Record ID: {record_id}"))

            # Date input
            self.input_layout.addWidget(QLabel("Date (YYYY-MM-DD):"))
            self.date_input = QLineEdit(record[1])
            self.input_layout.addWidget(self.date_input)

            # Sleep time input
            self.input_layout.addWidget(QLabel("Sleep Time:"))
            self.sleep_input = QLineEdit(record[2])
            self.input_layout.addWidget(self.sleep_input)

            # Wake time input
            self.input_layout.addWidget(QLabel("Wake Time:"))
            self.wake_input = QLineEdit(record[3])
            self.input_layout.addWidget(self.wake_input)

            # Quality slider
            self.input_layout.addWidget(QLabel("Sleep Quality (1-10):"))
            slider_layout = QHBoxLayout()
            self.quality_input = QSlider(Qt.Orientation.Horizontal)
            self.quality_input.setMinimum(QUALITY_MIN)
            self.quality_input.setMaximum(QUALITY_MAX)
            self.quality_input.setValue(record[4])

            self.quality_value_label = QLabel(str(record[4]))
            self.quality_input.valueChanged.connect(self.update_quality_label)

            slider_layout.addWidget(self.quality_input)
            slider_layout.addWidget(self.quality_value_label)
            self.input_layout.addLayout(slider_layout)

            # Mood selection
            self.input_layout.addWidget(QLabel("Mood/Energy:"))
            self.mood_input = QComboBox()
            self.mood_input.addItems(MOOD_OPTIONS)
            self.mood_input.setCurrentText(record[5])
            self.input_layout.addWidget(self.mood_input)

            # Notes input
            self.input_layout.addWidget(QLabel("Notes:"))
            self.notes_input = QLineEdit(record[6] if record[6] else "")
            self.input_layout.addWidget(self.notes_input)

            # Action buttons
            update_btn = QPushButton("Update Record")
            update_btn.clicked.connect(lambda: self.update_entry(record_id))
            self.input_layout.addWidget(update_btn)

            cancel_btn = QPushButton("Cancel")
            cancel_btn.clicked.connect(self.show_buttons)
            self.input_layout.addWidget(cancel_btn)

            self.input_section.show()

        except Exception as e:
            print(f"Exception occurred: {e}")
            import traceback
            traceback.print_exc()
            QMessageBox.warning(self, "Error", f"Failed to load record:\n{e}")
            self.show_buttons()

    def update_quality_label(self, value):
        """Update quality label when slider value changes"""
        self.quality_value_label.setText(str(value))

    def show_buttons(self):
        """Hide input section and show button section"""
        self.input_section.hide()
        self.button_section.show()

    def add_entry(self):
        """Add a new sleep entry to database"""
        # Validate inputs
        is_valid, error_msg = validate_sleep_entry(
            self.date_input.text(),
            self.sleep_input.text(),
            self.wake_input.text(),
            self.quality_input.value()
        )

        if not is_valid:
            QMessageBox.warning(self, "Validation Error", error_msg)
            return

        try:
            create_add_record(
                self.date_input.text(),
                self.sleep_input.text(),
                self.wake_input.text(),
                self.quality_input.value(),
                self.mood_input.currentText(),
                self.notes_input.text()
            )
            QMessageBox.information(self, "Success", "New entry added!")
            self.show_buttons()
            self.load_data()
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to add entry:\n{e}")

    def update_entry(self, record_id):
        """Update an existing sleep entry"""
        # Validate inputs
        is_valid, error_msg = validate_sleep_entry(
            self.date_input.text(),
            self.sleep_input.text(),
            self.wake_input.text(),
            self.quality_input.value()
        )

        if not is_valid:
            QMessageBox.warning(self, "Validation Error", error_msg)
            return

        try:
            success = update_record(
                record_id,
                self.date_input.text(),
                self.sleep_input.text(),
                self.wake_input.text(),
                self.quality_input.value(),
                self.mood_input.currentText(),
                self.notes_input.text()
            )
            if success:
                QMessageBox.information(self, "Success", "Record updated successfully!")
                self.show_buttons()
                self.load_data()
            else:
                QMessageBox.warning(self, "Error", "Failed to update record.")
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to update record:\n{e}")

    def delete_entry_direct(self, record_id):
        """Delete entry with confirmation dialog"""
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("Confirm Delete")
        msg_box.setText(f"Are you sure you want to delete record ID {record_id}?")

        # Set custom icons
        try:
            msg_box.setWindowIcon(QIcon("../../assets/icon.jpg"))
        except:
            pass

        try:
            custom_icon = QIcon("../../assets/icondelete.jpg")
            pixmap = custom_icon.pixmap(64, 64)
            msg_box.setIconPixmap(pixmap)
        except:
            msg_box.setIcon(QMessageBox.Icon.Warning)

        msg_box.setStandardButtons(
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        msg_box.setDefaultButton(QMessageBox.StandardButton.No)
        msg_box.setStyleSheet(MESSAGE_BOX_STYLESHEET)

        reply = msg_box.exec()

        if reply == QMessageBox.StandardButton.Yes:
            try:
                success = delete_record(record_id)
                if success:
                    QMessageBox.information(self, "Deleted", "Record deleted successfully.")
                    self.load_data()
                else:
                    QMessageBox.warning(self, "Error", "Record not found.")
            except Exception as e:
                QMessageBox.warning(self, "Error", f"Failed to delete record:\n{e}")

    def show_analytics(self):
        """Open analytics dialog window"""
        analytics = SleepAnalytics(self)
        analytics.exec()
