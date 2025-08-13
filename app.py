from flask import Flask, render_template, request, jsonify
from database import (
    init_db,
    log_clock_in,
    log_clock_out,
    get_time_entries,
    get_weekly_hours,
    get_total_hours,
)
import traceback

app = Flask(__name__)

# Initialize database
init_db()


@app.route("/")
def index():
    # Get weekly hours and total hours for the main page
    weekly_hours = get_weekly_hours()
    total_hours = get_total_hours()
    return render_template(
        "index.html", weekly_hours=weekly_hours, total_hours=total_hours
    )


@app.route("/clock-in", methods=["POST"])
def clock_in():
    try:
        print("Clock in route hit!")  # Debug print
        entry_id = log_clock_in()
        return jsonify({"status": "success", "entry_id": entry_id})
    except Exception as e:
        print(f"Error in clock-in: {e}")
        print(traceback.format_exc())
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route("/clock-out", methods=["POST"])
def clock_out():
    try:
        print("Clock out route hit!")  # Debug print
        entry_id = request.json.get("entry_id")
        if not entry_id:
            return jsonify({"status": "error", "message": "No entry ID provided"}), 400
        log_clock_out(entry_id)
        return jsonify({"status": "success"})
    except Exception as e:
        print(f"Error in clock-out: {e}")
        print(traceback.format_exc())
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route("/entries", methods=["GET"])
def entries():
    try:
        time_entries = get_time_entries()
        return jsonify({"entries": time_entries})
    except Exception as e:
        print(f"Error fetching entries: {e}")
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route("/api/weekly-hours")
def api_weekly_hours():
    """
    API endpoint for weekly hours data
    """
    try:
        weekly_hours = get_weekly_hours()
        return jsonify(weekly_hours)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/total-hours")
def api_total_hours():
    """
    API endpoint for total hours
    """
    try:
        total_hours = get_total_hours()
        return jsonify({"total_hours": total_hours})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")  # Ensure it's accessible from all interfaces
