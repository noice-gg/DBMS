INSERT INTO Mission VALUES
(1,'Mars Orbiter Mission','Exploration','Completed'),
(2,'Chandrayaan-2','Lunar Mission','Completed'),
(3,'Chandrayaan-3','Lunar Mission','Completed'),
(4,'Artemis I','Deep Space','Completed'),
(5,'Europa Clipper','Exploration','Planned'),
(6,'JUICE','Exploration','Active'),
(7,'Voyager 1','Deep Space','Active'),
(8,'Voyager 2','Deep Space','Active'),
(9,'Mars 2020 Perseverance','Exploration','Active'),
(10,'Solar Orbiter','Solar Study','Active');

INSERT INTO LaunchVehicle VALUES
(101,'PSLV','ISRO',7600),
(102,'GSLV Mk III','ISRO',10000),
(103,'Falcon 9','SpaceX',7607),
(104,'Falcon Heavy','SpaceX',22800),
(105,'Ariane 5','ESA',16000),
(106,'SLS','NASA',39000);

INSERT INTO GroundStation VALUES
(201,'ISRO Telemetry Center','Bangalore'),
(202,'NASA Deep Space Network','California'),
(203,'ESA Ground Station','Spain'),
(204,'JAXA Tracking Center','Japan'),
(205,'SpaceX Control Center','Texas');

INSERT INTO Engineer VALUES
(301,'Dr Rao','Thermal Systems'),
(302,'Dr Mehta','Communication Systems'),
(303,'Dr Patel','Navigation Systems'),
(304,'Dr Sharma','Power Systems'),
(305,'Dr Singh','Propulsion Systems');

INSERT INTO MissionLaunch VALUES
(1,101,'2013-11-05','Sriharikota'),
(2,102,'2019-07-22','Sriharikota'),
(3,102,'2023-07-14','Sriharikota'),
(4,106,'2022-11-16','Kennedy Space Center'),
(5,103,'2024-10-10','Cape Canaveral');

INSERT INTO Spacecraft VALUES
(401,'Mangalyaan',1,1350),
(402,'Chandrayaan Orbiter',2,2379),
(403,'Chandrayaan Lander',3,1750),
(404,'Orion',4,26000),
(405,'Europa Explorer',5,3000);

INSERT INTO Orbit VALUES
(501,401,'Mars Orbit',42000,25),
(502,402,'Lunar Orbit',10000,30),
(503,403,'Lunar Surface Orbit',8000,20),
(504,404,'Deep Space Orbit',90000,15),
(505,405,'Jupiter Orbit',60000,22);

INSERT INTO Payload VALUES
(601,401,'Methane Sensor','Detect methane in Mars atmosphere'),
(602,402,'Terrain Mapping Camera','Map lunar surface'),
(603,403,'Lunar Seismometer','Study moonquakes'),
(604,404,'Deep Space Camera','Capture deep space images'),
(605,405,'Ice Radar','Study Europa ice crust');

INSERT INTO Subsystem VALUES
(701,'Communication',401),
(702,'Power System',401),
(703,'Navigation',402),
(704,'Thermal Control',403),
(705,'Propulsion',404);

INSERT INTO Sensor VALUES
(801,701,'Temperature Sensor',-50,120),
(802,702,'Voltage Sensor',0,24),
(803,703,'Pressure Sensor',0,10),
(804,704,'Thermal Sensor',-100,150),
(805,705,'Fuel Sensor',0,100);

INSERT INTO Telemetry VALUES
(901,801,201,'2026-03-10 10:30:00',45),
(902,802,202,'2026-03-10 10:31:00',18),
(903,803,203,'2026-03-10 10:32:00',5),
(904,804,204,'2026-03-10 10:33:00',160),
(905,805,205,'2026-03-10 10:34:00',70),
(906,801,201,'2026-03-10 10:40:00',40),
(907,801,201,'2026-03-10 10:41:00',42),
(908,802,202,'2026-03-10 10:42:00',20),
(909,803,203,'2026-03-10 10:43:00',7),
(910,804,204,'2026-03-10 10:44:00',170);

INSERT INTO Anomaly VALUES
(1001,904,'High Temperature','2026-03-10 10:33:10'),
(1002,910,'Critical Temperature','2026-03-10 10:44:10');

INSERT INTO Failure VALUES
(1101,1001,'Thermal System Overload','High','Under Investigation'),
(1102,1002,'Cooling System Failure','High','Under Investigation');

INSERT INTO FailureAssignment VALUES
(1101,301,'2026-03-11'),
(1102,302,'2026-03-12');

INSERT INTO MaintenanceLog VALUES
(1201,704,301,'2026-03-12','Thermal subsystem cooling adjustment');
