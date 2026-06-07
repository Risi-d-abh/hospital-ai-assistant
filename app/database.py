import sqlite3

def init_db():

    conn = sqlite3.connect("hospital.db")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS chats (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        symptoms TEXT,
        response TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_chat(symptoms, response):

    conn = sqlite3.connect("hospital.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO chats(symptoms, response)
        VALUES (?, ?)
        """,
        (symptoms, response)
    )

    conn.commit()
    conn.close()


def get_chats():

    conn = sqlite3.connect("hospital.db")

    cursor = conn.cursor()

    cursor.execute("""
    SELECT symptoms, response
    FROM chats
    ORDER BY id DESC
    """)

    chats = cursor.fetchall()

    conn.close()

    return chats

def get_recent_messages(limit=5):

    conn = sqlite3.connect("hospital.db")

    cursor = conn.cursor()

    cursor.execute("""
    SELECT symptoms, response
    FROM chats
    ORDER BY id DESC
    LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()

    conn.close()

    return rows[::-1]