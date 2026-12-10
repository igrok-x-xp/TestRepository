from db import get_connection, init_db

__version__ = "1.0.0"

def add_contact(name, phone):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO contacts (name, phone) VALUES (%s, %s)", (name, phone))
    conn.commit()
    cur.close()
    conn.close()

def get_contacts():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT name, phone FROM contacts")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

def delete_contact(name):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM contacts WHERE name = %s", (name,))
    conn.commit()
    cur.close()
    conn.close()

def hello():
    """Функция для проверки автодокументации."""
    return "Hello from Phonebook!"