import mysql.connector

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="gguser",
        password="pass123",
        database="SpaceMission"
    )