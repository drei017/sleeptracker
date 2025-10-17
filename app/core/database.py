import sqlite3

# Use consistent database name
DB_NAME = "sleepTracker.db"

def init_table():
    conn = sqlite3.connect(DB_NAME)
    stmt = """
        CREATE TABLE IF NOT EXISTS sleep_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            sleep_time TEXT NOT NULL,
            wake_time TEXT NOT NULL,
            sleep_quality INTEGER CHECK(sleep_quality BETWEEN 1 AND 10),
            mood_energy TEXT,
            notes TEXT DEFAULT ''
        );
    """
    conn.execute(stmt)
    conn.commit()
    conn.close()


def find(id: int):
    """Find a record by ID"""
    conn = sqlite3.connect(DB_NAME)  # Fixed: was "sleep_tracker.db"
    cursor = conn.execute("SELECT * FROM sleep_data WHERE id = ?", (id,))
    data = cursor.fetchone()
    conn.close()
    return data


def input_Data() -> dict:
    print("\nEnter new values (leave blank to keep old):")
    date = input("Date (YYYY-MM-DD): ")
    sleep_time = input("Sleep Time (e.g. 10:30 PM): ")
    wake_time = input("Wake Time (e.g. 6:30 AM): ")
    sleep_quality = input("Sleep Quality (1–10): ")
    mood_energy = input("Mood/Energy: ")
    notes = input("Notes: ")

    return {
        "date": date,
        "sleep_time": sleep_time,
        "wake_time": wake_time,
        "sleep_quality": sleep_quality,
        "mood_energy": mood_energy,
        "notes": notes
    }


def create_add_record(date: str, sleep_time: str, wake_time: str, sleep_quality: int, mood_energy: str, notes: str = ""):
    conn = sqlite3.connect(DB_NAME)
    stmt = """
        INSERT INTO sleep_data (date, sleep_time, wake_time, sleep_quality, mood_energy, notes)
        VALUES (?, ?, ?, ?, ?, ?)
    """
    conn.execute(stmt, (date, sleep_time, wake_time, sleep_quality, mood_energy, notes))
    conn.commit()
    conn.close()


def read_display_records():
    conn = sqlite3.connect(DB_NAME)
    stmt = "SELECT * FROM sleep_data"
    rows = conn.execute(stmt).fetchall()
    conn.close()
    return rows


def update_record(id: int, date: str, sleep_time: str, wake_time: str, sleep_quality: int, mood_energy: str, notes: str) -> bool:
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM sleep_data WHERE id=?", (id,))
    existing = cursor.fetchone()
    if not existing:
        conn.close()
        return False  # Record not found

    stmt = """
        UPDATE sleep_data
        SET date=?, 
            sleep_time=?, 
            wake_time=?, 
            sleep_quality=?, 
            mood_energy=?, 
            notes=?
        WHERE id = ? 
    """
    cursor.execute(stmt, (date, sleep_time, wake_time, sleep_quality, mood_energy, notes, id))
    conn.commit()
    conn.close()
    return True


def delete_record(id: int) -> bool:
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM sleep_data WHERE id=?", (id,))
    existing = cursor.fetchone()
    if not existing:
        conn.close()
        return False  # Record not found

    cursor.execute("DELETE FROM sleep_data WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return True


init_table()