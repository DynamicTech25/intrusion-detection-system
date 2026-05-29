from flask import Flask, render_template, jsonify
from state import get_state
from database import get_recent_alerts

app = Flask(__name__)

# =========================
# HOME DASHBOARD
# =========================
@app.route("/")
def home():

    state = get_state()

    # =========================
    # LOAD RECENT ALERTS
    # =========================
    recent_alerts = get_recent_alerts()

    # inject into dashboard state
    state["db_alerts"] = recent_alerts

    return render_template(
        "dashboard.html",
        data=state
    )


# =========================
# API STATE
# =========================
@app.route("/api/state")
def api_state():

    state = get_state()

    state["db_alerts"] = get_recent_alerts()

    return jsonify(state)


# =========================
# API ALERTS
# =========================
@app.route("/api/alerts")
def api_alerts():

    return jsonify({
        "alerts": get_recent_alerts()
    })


# =========================
# HEALTH CHECK
# =========================
@app.route("/health")
def health():

    return {
        "status": "running",
        "message": "IDS Dashboard is live"
    }


# =========================
# START SERVER
# =========================
if __name__ == "__main__":

    print("[DASHBOARD] Starting Flask server...")

    app.run(
        host="0.0.0.0",
        port=8000,
        debug=True
    )
