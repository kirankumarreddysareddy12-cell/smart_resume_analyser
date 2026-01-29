import mysql.connector
from mysql.connector import Error

def get_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",   # put your MySQL password if any
            database="resume_analyzer"
        )
        return connection
    except Error as e:
        print("Database connection error:", e)
        return None
