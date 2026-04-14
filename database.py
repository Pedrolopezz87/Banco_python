import mysql.connector

def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="roronoaD.zoro",
        database="banco_python"
    )