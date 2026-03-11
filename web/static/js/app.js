/* ═══════════════════════════════════════════════════════
   SPACE MISSION CONTROL — Frontend Logic
   SPA navigation, fetch-based CRUD, toast notifications
   ═══════════════════════════════════════════════════════ */

// ─── Helpers ─────────────────────────────────────────────
const $ = (sel) => document.querySelector(sel);
const $$ = (sel) => document.querySelectorAll(sel);

async function api(url, opts = {}) {
    opts.headers = { "Content-Type": "application/json", ...(opts.headers || {}) };
    if (opts.body && typeof opts.body !== "string") opts.body = JSON.stringify(opts.body);
    const res = await fetch(url, opts);
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "Request failed");
    return data;
}

function toast(msg, type = "success") {
    const el = document.createElement("div");
    el.className = `floating-toast floating-toast--${type}`;
    el.textContent = msg;
    $("#toast-container").appendChild(el);
    setTimeout(() => { el.style.opacity = "0"; setTimeout(() => el.remove(), 400); }, 3500);
}

function badge(text) {
    const cls = {
        active: "badge--active", completed: "badge--completed", planned: "badge--planned",
        high: "badge--high", critical: "badge--critical"
    }[text?.toLowerCase()] || "badge--ok";
    return `<span class="badge ${cls}">${text || "—"}</span>`;
}

// ─── Auth ────────────────────────────────────────────────
document.addEventListener("DOMContentLoaded", async () => {
    // Check session
    try {
        const me = await api("/api/auth/me");
        if (me.username) { showApp(me.username); return; }
    } catch (_) {}
    showLogin();
});

function showLogin() {
    $("#login-screen").style.display = "flex";
    $("#app-screen").style.display = "none";
}

function showApp(username) {
    $("#login-screen").style.display = "none";
    $("#app-screen").style.display = "flex";
    $("#user-display").textContent = username;
    loadDashboard();
}

$("#btn-login").addEventListener("click", async () => {
    const u = $("#login-user").value.trim();
    const p = $("#login-pass").value;
    if (!u || !p) return showLoginMsg("Please enter both fields", true);
    try {
        const res = await api("/api/auth/login", { method: "POST", body: { username: u, password: p } });
        showApp(res.username);
    } catch (e) { showLoginMsg(e.message, true); }
});

// Enter key on login
$("#login-pass").addEventListener("keydown", e => { if (e.key === "Enter") $("#btn-login").click(); });

$("#btn-signup").addEventListener("click", async () => {
    const u = $("#signup-user").value.trim();
    const p = $("#signup-pass").value;
    if (!u || !p) return showLoginMsg("Please fill both fields", true);
    try {
        await api("/api/auth/signup", { method: "POST", body: { username: u, password: p } });
        showLoginMsg("Account created! You can now log in.", false);
        setTimeout(() => { $("#show-login").click(); }, 1200);
    } catch (e) { showLoginMsg(e.message, true); }
});

$("#btn-logout").addEventListener("click", async () => {
    await api("/api/auth/logout", { method: "POST" });
    showLogin();
});

$("#show-signup").addEventListener("click", e => {
    e.preventDefault();
    $("#login-form-container").style.display = "none";
    $("#signup-form-container").style.display = "block";
    hideLoginMsg();
});
$("#show-login").addEventListener("click", e => {
    e.preventDefault();
    $("#signup-form-container").style.display = "none";
    $("#login-form-container").style.display = "block";
    hideLoginMsg();
});

function showLoginMsg(msg, isError) {
    const errEl = $("#login-error");
    const okEl  = $("#login-success");
    errEl.style.display = isError ? "block" : "none";
    okEl.style.display  = isError ? "none"  : "block";
    (isError ? errEl : okEl).textContent = msg;
}
function hideLoginMsg() {
    $("#login-error").style.display = "none";
    $("#login-success").style.display = "none";
}

// ─── SPA Navigation ─────────────────────────────────────
const pageTitles = {
    dashboard: "Dashboard", missions: "Missions", vehicles: "Launch Vehicles",
    spacecraft: "Spacecraft", telemetry: "Telemetry Monitor",
    anomalies: "Anomalies", failures: "Failure Reports",
    engineers: "Engineers", reports: "Reports & Analytics"
};

const pageLoaders = {
    dashboard: loadDashboard, missions: loadMissions, vehicles: loadVehicles,
    spacecraft: loadSpacecraft, telemetry: loadTelemetry,
    anomalies: loadAnomalies, failures: loadFailures,
    engineers: loadEngineers, reports: () => loadReport("ms")
};

$$(".nav-item").forEach(item => {
    item.addEventListener("click", () => {
        const page = item.dataset.page;
        $$(".nav-item").forEach(n => n.classList.remove("active"));
        item.classList.add("active");
        $$(".page").forEach(p => p.classList.remove("active"));
        $(`#page-${page}`).classList.add("active");
        $("#page-title").textContent = pageTitles[page] || page;
        if (pageLoaders[page]) pageLoaders[page]();
    });
});

// ─── Dashboard ──────────────────────────────────────────
async function loadDashboard() {
    try {
        const s = await api("/api/dashboard/stats");
        const statDefs = [
            { icon: "🪐", label: "Total Missions",   val: s.missions,   from: "#0077b6", to: "#00e5ff" },
            { icon: "✅", label: "Active Missions",   val: s.active,     from: "#00c853", to: "#69f0ae" },
            { icon: "🛰️", label: "Spacecraft",        val: s.spacecraft, from: "#7c3aed", to: "#b388ff" },
            { icon: "🚀", label: "Launch Vehicles",   val: s.vehicles,   from: "#ff6d00", to: "#ffab40" },
            { icon: "⚠️", label: "Anomalies",         val: s.anomalies,  from: "#c62828", to: "#ff5252" },
            { icon: "👨‍🚀", label: "Engineers",         val: s.engineers,  from: "#00838f", to: "#00e5ff" },
            { icon: "📡", label: "Ground Stations",   val: s.stations,   from: "#4527a0", to: "#b388ff" },
            { icon: "📊", label: "Telemetry Records", val: s.telemetry,  from: "#1b5e20", to: "#69f0ae" },
        ];
        $("#stats-grid").innerHTML = statDefs.map(d => `
            <div class="stat-card" style="--accent-from:${d.from};--accent-to:${d.to}">
                <div class="stat-icon">${d.icon}</div>
                <div class="stat-value">${d.val}</div>
                <div class="stat-label">${d.label}</div>
            </div>
        `).join("");

        // Recent launches
        const launches = await api("/api/reports/mission-launches");
        $("#recent-launches").innerHTML = launches.length
            ? launches.slice(0, 5).map(l => `
                <div class="launch-item">
                    <span class="launch-name">${l.mission_name} — ${l.vehicle_name}</span>
                    <span class="launch-date">${l.launch_date}</span>
                </div>
            `).join("")
            : '<p style="color:var(--text-muted)">No launch data</p>';

        // Anomalies
        const anomalies = await api("/api/anomalies");
        $("#active-anomalies").innerHTML = anomalies.length
            ? anomalies.map(a => `
                <div class="anomaly-item">
                    <span class="anomaly-sensor">${a.sensor_name}</span>
                    ${badge(a.severity)}
                </div>
            `).join("")
            : '<p style="color:var(--text-muted)">No anomalies detected</p>';
    } catch (e) { toast(e.message, "error"); }
}

// ─── Generic table render ────────────────────────────────
let selectedRows = {};

function renderTable(tableId, rows, columns, onSelect) {
    const tbody = $(`#${tableId} tbody`);
    tbody.innerHTML = rows.map((r, i) => {
        const cells = columns.map(c => {
            if (c.render) return `<td>${c.render(r)}</td>`;
            return `<td>${r[c.key] ?? "—"}</td>`;
        }).join("");
        return `<tr data-idx="${i}">${cells}</tr>`;
    }).join("");

    tbody.querySelectorAll("tr").forEach(tr => {
        tr.addEventListener("click", () => {
            tbody.querySelectorAll("tr").forEach(t => t.classList.remove("selected"));
            tr.classList.add("selected");
            const idx = parseInt(tr.dataset.idx);
            selectedRows[tableId] = rows[idx];
            if (onSelect) onSelect(rows[idx]);
        });
    });
}

// ─── Missions CRUD ──────────────────────────────────────
async function loadMissions() {
    const rows = await api("/api/missions");
    renderTable("table-missions", rows, [
        { key: "mission_id" },
        { key: "mission_name" },
        { key: "mission_type" },
        { render: r => badge(r.status) }
    ], r => {
        $("#m-id").value    = r.mission_id;
        $("#m-name").value  = r.mission_name;
        $("#m-type").value  = r.mission_type;
        $("#m-status").value = r.status;
    });
}

const crud = {
    missions: {
        async insert() {
            try {
                await api("/api/missions", { method: "POST", body: {
                    mission_id:   parseInt($("#m-id").value),
                    mission_name: $("#m-name").value,
                    mission_type: $("#m-type").value,
                    status:       $("#m-status").value
                }});
                toast("Mission added"); loadMissions(); clearFields("m-id","m-name","m-type","m-status");
            } catch (e) { toast(e.message, "error"); }
        },
        async update() {
            try {
                const id = parseInt($("#m-id").value);
                await api(`/api/missions/${id}`, { method: "PUT", body: {
                    mission_name: $("#m-name").value,
                    mission_type: $("#m-type").value,
                    status:       $("#m-status").value
                }});
                toast("Mission updated"); loadMissions();
            } catch (e) { toast(e.message, "error"); }
        },
        async remove() {
            const sel = selectedRows["table-missions"];
            if (!sel) return toast("Select a mission first", "error");
            try {
                await api(`/api/missions/${sel.mission_id}`, { method: "DELETE" });
                toast("Mission deleted"); loadMissions(); clearFields("m-id","m-name","m-type","m-status");
            } catch (e) { toast(e.message, "error"); }
        }
    },

    // ── Vehicles ──
    vehicles: {
        async insert() {
            try {
                await api("/api/vehicles", { method: "POST", body: {
                    vehicle_id:     parseInt($("#v-id").value),
                    vehicle_name:   $("#v-name").value,
                    manufacturer:   $("#v-man").value,
                    thrust_capacity: parseFloat($("#v-thrust").value)
                }});
                toast("Vehicle added"); loadVehicles(); clearFields("v-id","v-name","v-man","v-thrust");
            } catch (e) { toast(e.message, "error"); }
        },
        async update() {
            try {
                const id = parseInt($("#v-id").value);
                await api(`/api/vehicles/${id}`, { method: "PUT", body: {
                    vehicle_name:   $("#v-name").value,
                    manufacturer:   $("#v-man").value,
                    thrust_capacity: parseFloat($("#v-thrust").value)
                }});
                toast("Vehicle updated"); loadVehicles();
            } catch (e) { toast(e.message, "error"); }
        },
        async remove() {
            const sel = selectedRows["table-vehicles"];
            if (!sel) return toast("Select a vehicle first", "error");
            try {
                await api(`/api/vehicles/${sel.vehicle_id}`, { method: "DELETE" });
                toast("Vehicle deleted"); loadVehicles(); clearFields("v-id","v-name","v-man","v-thrust");
            } catch (e) { toast(e.message, "error"); }
        }
    },

    // ── Spacecraft ──
    spacecraft: {
        async insert() {
            try {
                await api("/api/spacecraft", { method: "POST", body: {
                    spacecraft_id:   parseInt($("#sc-id").value),
                    spacecraft_name: $("#sc-name").value,
                    mission_id:      parseInt($("#sc-mid").value),
                    weight:          parseFloat($("#sc-weight").value)
                }});
                toast("Spacecraft added"); loadSpacecraft(); clearFields("sc-id","sc-name","sc-mid","sc-weight");
            } catch (e) { toast(e.message, "error"); }
        },
        async update() {
            try {
                const id = parseInt($("#sc-id").value);
                await api(`/api/spacecraft/${id}`, { method: "PUT", body: {
                    spacecraft_name: $("#sc-name").value,
                    mission_id:      parseInt($("#sc-mid").value),
                    weight:          parseFloat($("#sc-weight").value)
                }});
                toast("Spacecraft updated"); loadSpacecraft();
            } catch (e) { toast(e.message, "error"); }
        },
        async remove() {
            const sel = selectedRows["table-spacecraft"];
            if (!sel) return toast("Select a spacecraft first", "error");
            try {
                await api(`/api/spacecraft/${sel.spacecraft_id}`, { method: "DELETE" });
                toast("Spacecraft deleted"); loadSpacecraft(); clearFields("sc-id","sc-name","sc-mid","sc-weight");
            } catch (e) { toast(e.message, "error"); }
        }
    },

    // ── Engineers ──
    engineers: {
        async insert() {
            try {
                await api("/api/engineers", { method: "POST", body: {
                    engineer_id:    parseInt($("#e-id").value),
                    name:           $("#e-name").value,
                    specialization: $("#e-spec").value
                }});
                toast("Engineer added"); loadEngineers(); clearFields("e-id","e-name","e-spec");
            } catch (e) { toast(e.message, "error"); }
        },
        async remove() {
            const sel = selectedRows["table-engineers"];
            if (!sel) return toast("Select an engineer first", "error");
            try {
                await api(`/api/engineers/${sel.engineer_id}`, { method: "DELETE" });
                toast("Engineer deleted"); loadEngineers(); clearFields("e-id","e-name","e-spec");
            } catch (e) { toast(e.message, "error"); }
        }
    }
};

function clearFields(...ids) { ids.forEach(id => { const el = $(`#${id}`); if(el) el.value = ""; }); }

// ─── Read-only tables ────────────────────────────────────
async function loadVehicles() {
    const rows = await api("/api/vehicles");
    renderTable("table-vehicles", rows, [
        { key: "vehicle_id" }, { key: "vehicle_name" },
        { key: "manufacturer" },
        { render: r => `${Number(r.thrust_capacity).toLocaleString()} kN` }
    ], r => {
        $("#v-id").value     = r.vehicle_id;
        $("#v-name").value   = r.vehicle_name;
        $("#v-man").value    = r.manufacturer;
        $("#v-thrust").value = r.thrust_capacity;
    });
}

async function loadSpacecraft() {
    const rows = await api("/api/spacecraft");
    renderTable("table-spacecraft", rows, [
        { key: "spacecraft_id" }, { key: "spacecraft_name" },
        { key: "mission_id" },
        { render: r => `${Number(r.weight).toLocaleString()} kg` }
    ], r => {
        $("#sc-id").value     = r.spacecraft_id;
        $("#sc-name").value   = r.spacecraft_name;
        $("#sc-mid").value    = r.mission_id;
        $("#sc-weight").value = r.weight;
    });
}

async function loadTelemetry() {
    const rows = await api("/api/telemetry");
    renderTable("table-telemetry", rows, [
        { key: "telemetry_id" }, { key: "sensor_name" }, { key: "station_name" },
        { render: r => `<span style="font-family:var(--font-mono);font-size:0.8rem">${r.reading_time}</span>` },
        { render: r => r.value },
        { render: r => `${r.safe_min} — ${r.safe_max}` },
        { render: r => {
            const inRange = r.value >= r.safe_min && r.value <= r.safe_max;
            return inRange ? badge("OK") : badge("Critical");
        }}
    ]);
}

async function loadAnomalies() {
    const rows = await api("/api/anomalies");
    renderTable("table-anomalies", rows, [
        { key: "anomaly_id" }, { key: "sensor_name" },
        { render: r => r.value },
        { render: r => `${r.safe_min} — ${r.safe_max}` },
        { render: r => badge(r.severity) },
        { render: r => `<span style="font-family:var(--font-mono);font-size:0.8rem">${r.detected_time}</span>` }
    ]);
}

async function loadFailures() {
    const rows = await api("/api/failures");
    renderTable("table-failures", rows, [
        { key: "failure_id" }, { key: "anomaly_id" },
        { key: "root_cause" },
        { render: r => badge(r.impact_level) },
        { render: r => badge(r.severity) },
        { render: r => badge(r.resolution_status === "Under Investigation" ? "Warn" : r.resolution_status) },
        { render: r => `<select class="resolution-select" data-fid="${r.failure_id}" style="padding:4px 8px;border-radius:6px;background:rgba(0,0,0,0.3);color:var(--text-primary);border:1px solid rgba(255,255,255,0.1);font-size:0.78rem">
            <option ${r.resolution_status === "Under Investigation" ? "selected" : ""}>Under Investigation</option>
            <option ${r.resolution_status === "Resolved" ? "selected" : ""}>Resolved</option>
            <option ${r.resolution_status === "Escalated" ? "selected" : ""}>Escalated</option>
        </select>` }
    ]);
    // Attach change listeners
    $$(".resolution-select").forEach(sel => {
        sel.addEventListener("change", async () => {
            try {
                await api(`/api/failures/${sel.dataset.fid}`, { method: "PUT", body: { resolution_status: sel.value } });
                toast("Resolution updated"); loadFailures();
            } catch (e) { toast(e.message, "error"); }
        });
    });
}

async function loadEngineers() {
    const rows = await api("/api/engineers");
    renderTable("table-engineers", rows, [
        { key: "engineer_id" }, { key: "name" }, { key: "specialization" }
    ], r => {
        $("#e-id").value   = r.engineer_id;
        $("#e-name").value = r.name;
        $("#e-spec").value = r.specialization;
    });
}

// ─── Reports ─────────────────────────────────────────────
const reportConfigs = {
    ms: {
        url: "/api/reports/mission-spacecraft",
        columns: [
            { key: "mission_name", label: "Mission" },
            { key: "mission_type", label: "Type" },
            { render: r => badge(r.status), label: "Status" },
            { key: "spacecraft_name", label: "Spacecraft" },
            { render: r => r.weight ? `${Number(r.weight).toLocaleString()} kg` : "—", label: "Weight" },
            { key: "orbit_type", label: "Orbit" },
            { render: r => r.altitude ? `${Number(r.altitude).toLocaleString()} km` : "—", label: "Altitude" }
        ]
    },
    ml: {
        url: "/api/reports/mission-launches",
        columns: [
            { key: "mission_name", label: "Mission" },
            { key: "vehicle_name", label: "Vehicle" },
            { key: "manufacturer", label: "Manufacturer" },
            { key: "launch_date", label: "Launch Date" },
            { key: "launch_site", label: "Launch Site" }
        ]
    },
    orbits: {
        url: "/api/orbits",
        columns: [
            { key: "orbit_id", label: "Orbit ID" },
            { key: "spacecraft_name", label: "Spacecraft" },
            { key: "orbit_type", label: "Orbit Type" },
            { render: r => `${Number(r.altitude).toLocaleString()} km`, label: "Altitude (km)" },
            { render: r => `${r.inclination}°`, label: "Inclination" }
        ]
    },
    payloads: {
        url: "/api/payloads",
        columns: [
            { key: "payload_id", label: "ID" },
            { key: "spacecraft_name", label: "Spacecraft" },
            { key: "payload_name", label: "Payload" },
            { key: "purpose", label: "Purpose" }
        ]
    },
    maintenance: {
        url: "/api/maintenance",
        columns: [
            { key: "log_id", label: "Log ID" },
            { key: "subsystem_name", label: "Subsystem" },
            { key: "engineer_name", label: "Engineer" },
            { key: "maintenance_date", label: "Date" },
            { key: "description", label: "Description" }
        ]
    },
    stations: {
        url: "/api/stations",
        columns: [
            { key: "station_id", label: "ID" },
            { key: "station_name", label: "Station Name" },
            { key: "location", label: "Location" }
        ]
    }
};

async function loadReport(type) {
    const cfg = reportConfigs[type];
    if (!cfg) return;

    // Update active tab
    $$(".report-tab").forEach(t => {
        t.classList.toggle("active", t.dataset.report === type);
        if (t.dataset.report === type) {
            t.className = "btn btn--primary report-tab active";
        } else {
            t.className = "btn btn--outline report-tab";
        }
    });

    const rows = await api(cfg.url);
    // Set headers
    const thead = $("#table-reports thead tr");
    thead.innerHTML = cfg.columns.map(c => `<th>${c.label || ""}</th>`).join("");
    renderTable("table-reports", rows, cfg.columns);
}

$$(".report-tab").forEach(tab => {
    tab.addEventListener("click", () => loadReport(tab.dataset.report));
});
