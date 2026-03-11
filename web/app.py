"""
Space Mission DBMS — Flask Backend
Serves REST API + static frontend on localhost:5000
"""
from flask import Flask, request, jsonify, render_template, session, redirect
import mysql.connector
from functools import wraps
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)

# ─── Database helper ────────────────────────────────────────────
def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="gguser",
        password="pass123",
        database="SpaceMission"
    )

def query(sql, params=None, commit=False):
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    cur.execute(sql, params or ())
    if commit:
        conn.commit()
        affected = cur.rowcount
        cur.close()
        conn.close()
        return affected
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

# ─── Auth helpers ───────────────────────────────────────────────
def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if "user" not in session:
            return jsonify({"error": "Not authenticated"}), 401
        return f(*args, **kwargs)
    return decorated

# ─── Pages ──────────────────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html")

# ─── Auth API ───────────────────────────────────────────────────
@app.route("/api/auth/login", methods=["POST"])
def api_login():
    data = request.json
    rows = query(
        "SELECT * FROM Users WHERE username=%s AND password=%s",
        (data.get("username"), data.get("password"))
    )
    if rows:
        session["user"] = data["username"]
        return jsonify({"ok": True, "username": data["username"]})
    return jsonify({"error": "Invalid credentials"}), 401

@app.route("/api/auth/signup", methods=["POST"])
def api_signup():
    data = request.json
    try:
        query(
            "INSERT INTO Users(username, password) VALUES(%s, %s)",
            (data["username"], data["password"]),
            commit=True
        )
        return jsonify({"ok": True})
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route("/api/auth/logout", methods=["POST"])
def api_logout():
    session.pop("user", None)
    return jsonify({"ok": True})

@app.route("/api/auth/me")
def api_me():
    if "user" in session:
        return jsonify({"username": session["user"]})
    return jsonify({"username": None})

# ─── Dashboard stats ───────────────────────────────────────────
@app.route("/api/dashboard/stats")
@login_required
def dashboard_stats():
    stats = {}
    stats["missions"]   = query("SELECT COUNT(*) AS c FROM Mission")[0]["c"]
    stats["active"]     = query("SELECT COUNT(*) AS c FROM Mission WHERE status='Active'")[0]["c"]
    stats["spacecraft"] = query("SELECT COUNT(*) AS c FROM Spacecraft")[0]["c"]
    stats["vehicles"]   = query("SELECT COUNT(*) AS c FROM LaunchVehicle")[0]["c"]
    stats["anomalies"]  = query("SELECT COUNT(*) AS c FROM Anomaly")[0]["c"]
    stats["engineers"]  = query("SELECT COUNT(*) AS c FROM Engineer")[0]["c"]
    stats["stations"]   = query("SELECT COUNT(*) AS c FROM GroundStation")[0]["c"]
    stats["telemetry"]  = query("SELECT COUNT(*) AS c FROM Telemetry")[0]["c"]
    return jsonify(stats)

# ═══════════════════════════════════════════════════════════════
#  CRUD ENDPOINTS — each table gets GET (list), POST, PUT, DELETE
# ═══════════════════════════════════════════════════════════════

# ── Mission ─────────────────────────────────────────────────────
@app.route("/api/missions")
@login_required
def list_missions():
    return jsonify(query("SELECT * FROM Mission"))

@app.route("/api/missions", methods=["POST"])
@login_required
def add_mission():
    d = request.json
    query("INSERT INTO Mission VALUES(%s,%s,%s,%s)",
          (d["mission_id"], d["mission_name"], d["mission_type"], d["status"]),
          commit=True)
    return jsonify({"ok": True}), 201

@app.route("/api/missions/<int:mid>", methods=["PUT"])
@login_required
def update_mission(mid):
    d = request.json
    query("UPDATE Mission SET mission_name=%s, mission_type=%s, status=%s WHERE mission_id=%s",
          (d["mission_name"], d["mission_type"], d["status"], mid),
          commit=True)
    return jsonify({"ok": True})

@app.route("/api/missions/<int:mid>", methods=["DELETE"])
@login_required
def delete_mission(mid):
    query("DELETE FROM Mission WHERE mission_id=%s", (mid,), commit=True)
    return jsonify({"ok": True})

# ── Launch Vehicles ─────────────────────────────────────────────
@app.route("/api/vehicles")
@login_required
def list_vehicles():
    return jsonify(query("SELECT * FROM LaunchVehicle"))

@app.route("/api/vehicles", methods=["POST"])
@login_required
def add_vehicle():
    d = request.json
    query("INSERT INTO LaunchVehicle VALUES(%s,%s,%s,%s)",
          (d["vehicle_id"], d["vehicle_name"], d["manufacturer"], d["thrust_capacity"]),
          commit=True)
    return jsonify({"ok": True}), 201

@app.route("/api/vehicles/<int:vid>", methods=["PUT"])
@login_required
def update_vehicle(vid):
    d = request.json
    query("UPDATE LaunchVehicle SET vehicle_name=%s, manufacturer=%s, thrust_capacity=%s WHERE vehicle_id=%s",
          (d["vehicle_name"], d["manufacturer"], d["thrust_capacity"], vid),
          commit=True)
    return jsonify({"ok": True})

@app.route("/api/vehicles/<int:vid>", methods=["DELETE"])
@login_required
def delete_vehicle(vid):
    query("DELETE FROM LaunchVehicle WHERE vehicle_id=%s", (vid,), commit=True)
    return jsonify({"ok": True})

# ── Spacecraft ──────────────────────────────────────────────────
@app.route("/api/spacecraft")
@login_required
def list_spacecraft():
    return jsonify(query("SELECT * FROM Spacecraft"))

@app.route("/api/spacecraft", methods=["POST"])
@login_required
def add_spacecraft():
    d = request.json
    query("INSERT INTO Spacecraft VALUES(%s,%s,%s,%s)",
          (d["spacecraft_id"], d["spacecraft_name"], d["mission_id"], d["weight"]),
          commit=True)
    return jsonify({"ok": True}), 201

@app.route("/api/spacecraft/<int:sid>", methods=["PUT"])
@login_required
def update_spacecraft(sid):
    d = request.json
    query("UPDATE Spacecraft SET spacecraft_name=%s, mission_id=%s, weight=%s WHERE spacecraft_id=%s",
          (d["spacecraft_name"], d["mission_id"], d["weight"], sid),
          commit=True)
    return jsonify({"ok": True})

@app.route("/api/spacecraft/<int:sid>", methods=["DELETE"])
@login_required
def delete_spacecraft(sid):
    query("DELETE FROM Spacecraft WHERE spacecraft_id=%s", (sid,), commit=True)
    return jsonify({"ok": True})

# ── Telemetry (read-only) ──────────────────────────────────────
@app.route("/api/telemetry")
@login_required
def list_telemetry():
    rows = query("""
        SELECT t.telemetry_id, s.sensor_name, g.station_name,
               t.reading_time, t.value, s.safe_min, s.safe_max
        FROM Telemetry t
        JOIN Sensor s ON t.sensor_id = s.sensor_id
        JOIN GroundStation g ON t.station_id = g.station_id
        ORDER BY t.reading_time DESC
    """)
    # Convert datetime objects to strings
    for r in rows:
        if r.get("reading_time"):
            r["reading_time"] = str(r["reading_time"])
    return jsonify(rows)

# ── Anomalies ──────────────────────────────────────────────────
@app.route("/api/anomalies")
@login_required
def list_anomalies():
    rows = query("""
        SELECT a.anomaly_id, a.severity, a.detected_time,
               s.sensor_name, t.value, s.safe_min, s.safe_max
        FROM Anomaly a
        JOIN Telemetry t ON a.telemetry_id = t.telemetry_id
        JOIN Sensor s ON t.sensor_id = s.sensor_id
        ORDER BY a.detected_time DESC
    """)
    for r in rows:
        if r.get("detected_time"):
            r["detected_time"] = str(r["detected_time"])
    return jsonify(rows)

# ── Failures ───────────────────────────────────────────────────
@app.route("/api/failures")
@login_required
def list_failures():
    return jsonify(query("""
        SELECT f.failure_id, f.root_cause, f.impact_level, f.resolution_status,
               a.severity, a.anomaly_id
        FROM Failure f
        JOIN Anomaly a ON f.anomaly_id = a.anomaly_id
    """))

@app.route("/api/failures/<int:fid>", methods=["PUT"])
@login_required
def update_failure(fid):
    d = request.json
    query("UPDATE Failure SET resolution_status=%s WHERE failure_id=%s",
          (d["resolution_status"], fid), commit=True)
    return jsonify({"ok": True})

# ── Engineers ──────────────────────────────────────────────────
@app.route("/api/engineers")
@login_required
def list_engineers():
    return jsonify(query("SELECT * FROM Engineer"))

@app.route("/api/engineers", methods=["POST"])
@login_required
def add_engineer():
    d = request.json
    query("INSERT INTO Engineer VALUES(%s,%s,%s)",
          (d["engineer_id"], d["name"], d["specialization"]),
          commit=True)
    return jsonify({"ok": True}), 201

@app.route("/api/engineers/<int:eid>", methods=["DELETE"])
@login_required
def delete_engineer(eid):
    query("DELETE FROM Engineer WHERE engineer_id=%s", (eid,), commit=True)
    return jsonify({"ok": True})

# ── Ground Stations ────────────────────────────────────────────
@app.route("/api/stations")
@login_required
def list_stations():
    return jsonify(query("SELECT * FROM GroundStation"))

# ── Orbits ─────────────────────────────────────────────────────
@app.route("/api/orbits")
@login_required
def list_orbits():
    return jsonify(query("""
        SELECT o.orbit_id, sc.spacecraft_name, o.orbit_type, o.altitude, o.inclination
        FROM Orbit o
        JOIN Spacecraft sc ON o.spacecraft_id = sc.spacecraft_id
    """))

# ── Payloads ───────────────────────────────────────────────────
@app.route("/api/payloads")
@login_required
def list_payloads():
    return jsonify(query("""
        SELECT p.payload_id, sc.spacecraft_name, p.payload_name, p.purpose
        FROM Payload p
        JOIN Spacecraft sc ON p.spacecraft_id = sc.spacecraft_id
    """))

# ── Maintenance Logs ──────────────────────────────────────────
@app.route("/api/maintenance")
@login_required
def list_maintenance():
    rows = query("""
        SELECT ml.log_id, sub.subsystem_name, e.name AS engineer_name,
               ml.maintenance_date, ml.description
        FROM MaintenanceLog ml
        JOIN Subsystem sub ON ml.subsystem_id = sub.subsystem_id
        JOIN Engineer e ON ml.engineer_id = e.engineer_id
        ORDER BY ml.maintenance_date DESC
    """)
    for r in rows:
        if r.get("maintenance_date"):
            r["maintenance_date"] = str(r["maintenance_date"])
    return jsonify(rows)

# ── Reports (join queries) ─────────────────────────────────────
@app.route("/api/reports/mission-spacecraft")
@login_required
def report_mission_spacecraft():
    return jsonify(query("""
        SELECT m.mission_name, m.mission_type, m.status,
               sc.spacecraft_name, sc.weight,
               o.orbit_type, o.altitude
        FROM Mission m
        LEFT JOIN Spacecraft sc ON m.mission_id = sc.mission_id
        LEFT JOIN Orbit o ON sc.spacecraft_id = o.spacecraft_id
        ORDER BY m.mission_id
    """))

@app.route("/api/reports/mission-launches")
@login_required
def report_mission_launches():
    rows = query("""
        SELECT m.mission_name, lv.vehicle_name, lv.manufacturer,
               ml.launch_date, ml.launch_site
        FROM MissionLaunch ml
        JOIN Mission m ON ml.mission_id = m.mission_id
        JOIN LaunchVehicle lv ON ml.vehicle_id = lv.vehicle_id
        ORDER BY ml.launch_date DESC
    """)
    for r in rows:
        if r.get("launch_date"):
            r["launch_date"] = str(r["launch_date"])
    return jsonify(rows)

# ─── Run ────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
