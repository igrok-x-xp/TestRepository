import psycopg2

def get_connection():
    return psycopg2.connect(
        dbname='testdb',
        user='postgres',
        password='postgres',
        host='localhost',
        port='5432'
    )

def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute('''CREATE TABLE IF NOT EXISTS contacts (id SERIAL PRIMARY KEY, name TEXT, phone TEXT)''')
    conn.commit()
    cur.close()
    conn.close()
