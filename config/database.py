
import mysql.connector
from mysql.connector import Error


def connect_database():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="student_task_management",
            port=3306,
            connection_timeout=5
        )

        if connection.is_connected():
            print("Berhasil terhubung ke database!")
            return connection

    except Error as e:
        print("Koneksi database gagal:", e)

    return None
