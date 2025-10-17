# Sleep Tracker 🌙

A beautiful, feature-rich desktop application for tracking and analyzing your sleep patterns. Built with PyQt6 and SQLite, featuring stunning visualizations and an intuitive dark-themed interface.


## ✨ Features

### Core Functionality
- **Sleep Record Management**: Add, update, and delete sleep entries with ease
- **Comprehensive Tracking**: Record sleep time, wake time, quality (1-10 scale), mood/energy levels, and custom notes
- **Automatic Duration Calculation**: Automatically calculates sleep duration from your sleep and wake times
- **Data Persistence**: All data stored securely in a local SQLite database

### Analytics & Insights
- **Sleep Duration Trend Analysis**: Visualize your sleep patterns over time with trend lines
- **Average Sleep Tracking**: Track your average sleep duration and quality
- **Quality Distribution**: See how your sleep quality varies with pie charts
- **Comprehensive Dashboard**: View multiple metrics at once with a 2x2 dashboard layout
- **Historical Data Visualization**: Charts powered by Matplotlib for professional-looking analytics

### User Interface
- **Modern Dark Theme**: Eye-friendly dark interface with custom styling
- **Custom Background Images**: Personalized nighttime-themed backgrounds
- **Responsive Layout**: Clean, organized interface with proper spacing
- **Action Buttons**: Quick edit and delete actions for each record
- **Input Validation**: Ensures data integrity with built-in validation
- **User-Friendly Forms**: Intuitive input forms with placeholders and sliders

## 🖼️ Screenshots

### Main Interface
![Main Window](assets/screenshots/main-window.png)
*The main window displays all your sleep records in a beautiful dark-themed table with quick action buttons*

### Update Entry Form
![Update Entry](assets/screenshots/update-window.png)
*Edit existing records with pre-filled data and matching elegant styling*

### Analytics Dashboard
![Analytics Dashboard](assets/screenshots/analytics-window.png)
*View comprehensive sleep analytics including duration trends, quality distribution, and average metrics*

### Analytics Charts
![Analytics Charts](assets/screenshots/analytics-charts.png)
*Detailed visualization of sleep quality distribution, duration histogram, and key sleep metrics*

## 📋 Requirements

- Python 3.8 or higher
- PyQt6
- NumPy
- Matplotlib
- SQLite3 (included with Python)

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/sleep-tracker.git
   cd sleep-tracker
   ```

2. **Install required dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Add background images** (optional)
   Place your custom background images in the `assets/` folder:
   - `nightwalllpaper.jpg` - Main window background
   - `tablebg2.jpg` - Table background
   - `icon.jpg` - Application icon
   - `icondelete.jpg` - Delete confirmation icon

4. **Run the application**
   ```bash
   python main.py
   ```

## 📦 Project Structure

```
sleep-tracker/
├── app/
│   ├── core/
│   │   ├── __init__.py
│   │   ├── database.py       # Database operations (CRUD)
│   │   └── validator.py      # Input validation logic
│   ├── features/
│   │   ├── __init__.py
│   │   ├── gui.py            # Main GUI components
│   │   ├── styles.py         # UI styling and constants
│   │   └── utils.py          # Utility functions & analytics
│   └── shell/
│       └── __init__.py
├── assets/
│   ├── nightwalllpaper.jpg   # Main background image
│   ├── tablebg2.jpg          # Table background image
│   ├── icon.jpg              # App icon
│   └── icondelete.jpg        # Delete icon
├── main.py                   # Application entry point
├── sleepTracker.db          # SQLite database (auto-generated)
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🎯 Usage

### Adding a Sleep Entry

1. Click the **"Add Entry"** button
2. Fill in the form:
   - **Date**: Format `YYYY-MM-DD` (e.g., 2025-10-14)
   - **Sleep Time**: Format `HH:MM AM/PM` (e.g., 10:30 PM)
   - **Wake Time**: Format `HH:MM AM/PM` (e.g., 6:30 AM)
   - **Quality**: Use the slider (1-10 scale)
   - **Mood/Energy**: Select from dropdown (Energized, Moderate, Lethargic)
   - **Notes**: Optional additional information
3. Click **"Save Entry"** to add the record

### Updating an Entry

1. Click the **✏️ (edit)** button next to any record
2. Modify the fields as needed
3. Click **"Update Record"** to save changes

### Deleting an Entry

1. Click the **🗑️ (delete)** button next to any record
2. Confirm the deletion in the popup dialog

### Viewing Analytics

1. Click the **"View Analytics"** button
2. Choose from:
   - **Sleep Duration Trend**: View your sleep duration over time with trend analysis
   - **Full Dashboard**: See comprehensive metrics including quality breakdown and averages

## 🔧 Configuration

### Customizing Styles

Edit `app/features/styles.py` to customize colors, fonts, and layout:

```python
# Example: Change primary color
COLORS = {
    'primary': '#89dceb',  # Change this to your preferred color
    # ... other colors
}
```

### Database Location

The database file `sleepTracker.db` is created in the project root. To change this, edit `DB_NAME` in `app/core/database.py`.

## 📊 Database Schema

```sql
CREATE TABLE sleep_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT NOT NULL,
    sleep_time TEXT NOT NULL,
    wake_time TEXT NOT NULL,
    sleep_quality INTEGER CHECK(sleep_quality BETWEEN 1 AND 10),
    mood_energy TEXT,
    notes TEXT DEFAULT ''
);
```

## 🎨 Key Features Explained

### Validation System
The app includes robust input validation:
- Date format checking
- Time format validation
- Quality range enforcement (1-10)
- Prevents invalid data entry

### Sleep Duration Calculation
Automatically handles:
- 12-hour (AM/PM) and 24-hour time formats
- Sleep sessions that cross midnight
- Fractional hour display

### Analytics Engine
Powered by Matplotlib and NumPy:
- Trend line calculation using polynomial regression
- Statistical analysis (averages, distributions)
- Professional chart styling with custom themes

## 🐛 Troubleshooting

### Background images not showing
- Ensure images are in the `assets/` folder
- Check that image paths in `styles.py` are correct
- Verify image files are in JPG format

### Database errors
- Delete `sleepTracker.db` to reset the database
- Check file permissions in the project directory

### Import errors
- Run `pip install -r requirements.txt` again
- Verify Python version is 3.8+

## 👨‍💻 Author

**Adrian A. Maratas**  
2nd Year Student in Bachelor Of Science In Computer Science

Created with ☕ and 🌙

## 🙏 Acknowledgments

- PyQt6 for the amazing GUI framework
- Matplotlib for beautiful visualizations
- The Python community for continuous support

---

**Happy Sleep Tracking! 😴💤**
