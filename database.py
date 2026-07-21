# database.py

import mysql.connector # type: ignore
from config import HOST, USER, PASSWORD, DATABASE

def get_connection():
    connection = mysql.connector.connect(
        host=HOST,
        user=USER,
        password=PASSWORD,
        database=DATABASE
    )
    return connection


def execute_query(query, values=None):
    conn = get_connection()
    cursor = conn.cursor()

    if values:
        cursor.execute(query, values)
    else:
        cursor.execute(query)

    conn.commit()
    conn.close()


def fetch_all(query):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(query)

    data = cursor.fetchall()

    conn.close()

    return data