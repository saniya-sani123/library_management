import mysql.connector

def connect():
    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="San24@pp_02",
        database="library_db"
    )
    return con
