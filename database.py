import sqlite3
from datetime import datetime, timedelta


def init_db():
    """Initialize the database with the correct table schema"""
    conn = sqlite3.connect("time_tracking.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS time_entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            clock_in DATETIME,
            clock_out DATETIME
        )
    """)
    conn.commit()
    conn.close()


def log_clock_in():
    """
    Log a clock-in time and return the entry ID

    Returns:
        int: ID of the newly created time entry
    """
    conn = sqlite3.connect("time_tracking.db")
    cursor = conn.cursor()

    # Use ISO format for consistent datetime storage
    current_time = datetime.now().isoformat()

    cursor.execute("INSERT INTO time_entries (clock_in) VALUES (?)", (current_time,))
    entry_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return entry_id


def log_clock_out(entry_id):
    """
    Log a clock-out time for a specific entry

    Args:
        entry_id (int): ID of the time entry to update
    """
    conn = sqlite3.connect("time_tracking.db")
    cursor = conn.cursor()

    # Use ISO format for consistent datetime storage
    current_time = datetime.now().isoformat()

    cursor.execute(
        "UPDATE time_entries SET clock_out = ? WHERE id = ?", (current_time, entry_id)
    )
    conn.commit()
    conn.close()


def format_datetime(dt_string):
    """
    Convert datetime string to a more readable format

    Args:
        dt_string (str): ISO format datetime string

    Returns:
        str: Formatted datetime string or 'Not recorded'
    """
    if not dt_string:
        return "Not recorded"

    try:
        # Convert string to datetime object
        dt = datetime.fromisoformat(dt_string)

        # Format to a more readable string
        return dt.strftime("%B %d, %Y at %I:%M %p")
    except Exception as e:
        print(f"Error formatting datetime: {e}")
        return dt_string


def get_time_entries():
    """
    Retrieve time entries with formatted datetime

    Returns:
        list: List of time entries with formatted dates
    """
    conn = sqlite3.connect("time_tracking.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM time_entries ORDER BY id DESC")
    entries = cursor.fetchall()
    conn.close()

    # Format entries for more readable output
    formatted_entries = []
    for entry in entries:
        formatted_entry = list(entry)
        # Format clock in and clock out times
        formatted_entry[1] = format_datetime(formatted_entry[1])
        formatted_entry[2] = format_datetime(formatted_entry[2])
        formatted_entries.append(formatted_entry)

    return formatted_entries


def get_weekly_hours():
    """
    Calculate total hours worked per week

    Returns:
        list of dict with weekly hours data
    """
    conn = sqlite3.connect("time_tracking.db")
    cursor = conn.cursor()

    # Query to group hours by week
    cursor.execute("""
        SELECT 
            strftime('%Y-%W', clock_in) as week,
            SUM(
                (julianday(clock_out) - julianday(clock_in)) * 24
            ) as total_hours
        FROM time_entries
        WHERE clock_out IS NOT NULL
        GROUP BY week
        ORDER BY week DESC
        LIMIT 12
    """)

    weekly_hours = []
    for row in cursor.fetchall():
        week, hours = row
        # Convert week to more readable format
        start_date = datetime.strptime(f"{week}-1", "%Y-%W-%w")
        week_label = f"{start_date.strftime('%b %d')} - {(start_date + timedelta(days=6)).strftime('%b %d')}"

        weekly_hours.append({"week": week_label, "hours": round(hours, 2)})

    conn.close()
    return weekly_hours


def get_total_hours():
    """
    Calculate total hours worked

    Returns:
        float: Total hours worked
    """
    conn = sqlite3.connect("time_tracking.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 
            SUM(
                (julianday(clock_out) - julianday(clock_in)) * 24
            ) as total_hours
        FROM time_entries
        WHERE clock_out IS NOT NULL
    """)

    result = cursor.fetchone()
    total_hours = result[0] if result[0] is not None else 0

    conn.close()
    return round(total_hours, 2)
