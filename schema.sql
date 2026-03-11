CREATE TABLE Mission (
    mission_id INT PRIMARY KEY,
    mission_name VARCHAR(100) NOT NULL,
    mission_type VARCHAR(50),
    status VARCHAR(50)
);

CREATE TABLE LaunchVehicle (
    vehicle_id INT PRIMARY KEY,
    vehicle_name VARCHAR(100) NOT NULL,
    manufacturer VARCHAR(100),
    thrust_capacity FLOAT
);

CREATE TABLE MissionLaunch (
    mission_id INT NOT NULL,
    vehicle_id INT NOT NULL,
    launch_date DATE,
    launch_site VARCHAR(100),
    PRIMARY KEY (mission_id, vehicle_id),
    FOREIGN KEY (mission_id) REFERENCES Mission(mission_id),
    FOREIGN KEY (vehicle_id) REFERENCES LaunchVehicle(vehicle_id)
);

CREATE TABLE Spacecraft (
    spacecraft_id INT PRIMARY KEY,
    spacecraft_name VARCHAR(100) NOT NULL,
    mission_id INT NOT NULL,
    weight FLOAT,
    FOREIGN KEY (mission_id) REFERENCES Mission(mission_id)
);

CREATE TABLE Orbit (
    orbit_id INT PRIMARY KEY,
    spacecraft_id INT UNIQUE NOT NULL,
    orbit_type VARCHAR(50),
    altitude FLOAT,
    inclination FLOAT,
    FOREIGN KEY (spacecraft_id) REFERENCES Spacecraft(spacecraft_id)
);

CREATE TABLE Payload (
    payload_id INT PRIMARY KEY,
    spacecraft_id INT NOT NULL,
    payload_name VARCHAR(100),
    purpose VARCHAR(200),
    FOREIGN KEY (spacecraft_id) REFERENCES Spacecraft(spacecraft_id)
);

CREATE TABLE Subsystem (
    subsystem_id INT PRIMARY KEY,
    subsystem_name VARCHAR(100) NOT NULL,
    spacecraft_id INT NOT NULL,
    FOREIGN KEY (spacecraft_id) REFERENCES Spacecraft(spacecraft_id)
);

CREATE TABLE Sensor (
    sensor_id INT PRIMARY KEY,
    subsystem_id INT NOT NULL,
    sensor_name VARCHAR(100) NOT NULL,
    safe_min FLOAT NOT NULL,
    safe_max FLOAT NOT NULL,
    FOREIGN KEY (subsystem_id) REFERENCES Subsystem(subsystem_id)
);

CREATE TABLE GroundStation (
    station_id INT PRIMARY KEY,
    station_name VARCHAR(100) NOT NULL,
    location VARCHAR(100)
);

CREATE TABLE Telemetry (
    telemetry_id INT PRIMARY KEY,
    sensor_id INT NOT NULL,
    station_id INT NOT NULL,
    reading_time DATETIME,
    value FLOAT,
    FOREIGN KEY (sensor_id) REFERENCES Sensor(sensor_id),
    FOREIGN KEY (station_id) REFERENCES GroundStation(station_id)
);

CREATE TABLE Anomaly (
    anomaly_id INT PRIMARY KEY,
    telemetry_id INT UNIQUE NOT NULL,
    severity VARCHAR(50),
    detected_time DATETIME,
    FOREIGN KEY (telemetry_id) REFERENCES Telemetry(telemetry_id)
);

CREATE TABLE Failure (
    failure_id INT PRIMARY KEY,
    anomaly_id INT UNIQUE NOT NULL,
    root_cause VARCHAR(200),
    impact_level VARCHAR(50),
    resolution_status VARCHAR(50),
    FOREIGN KEY (anomaly_id) REFERENCES Anomaly(anomaly_id)
);

CREATE TABLE Engineer (
    engineer_id INT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    specialization VARCHAR(100)
);

CREATE TABLE FailureAssignment (
    failure_id INT NOT NULL,
    engineer_id INT NOT NULL,
    assigned_date DATE,
    PRIMARY KEY (failure_id, engineer_id),
    FOREIGN KEY (failure_id) REFERENCES Failure(failure_id),
    FOREIGN KEY (engineer_id) REFERENCES Engineer(engineer_id)
);

CREATE TABLE MaintenanceLog (
    log_id INT PRIMARY KEY,
    subsystem_id INT NOT NULL,
    engineer_id INT NOT NULL,
    maintenance_date DATE,
    description VARCHAR(200),
    FOREIGN KEY (subsystem_id) REFERENCES Subsystem(subsystem_id),
    FOREIGN KEY (engineer_id) REFERENCES Engineer(engineer_id)
);

