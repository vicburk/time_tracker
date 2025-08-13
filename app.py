from flask import Flask, render_template, request, jsonify
from database import init_db, log_clock_in, log_clock_out, get_time_entries
import traceback

app = Flask(__name__)

# Initialize database
init_db()


@app.route("/")
def index():
    return render_template("index.html")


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


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")  # Ensure it's accessible from all interfaces

