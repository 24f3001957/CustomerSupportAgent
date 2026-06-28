import sqlite3
from pathlib import Path

DB_PATH = Path("memory/memory.db")


def get_connection():
    DB_PATH.parent.mkdir(exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    return conn


def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS conversations(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_message TEXT NOT NULL,

        assistant_message TEXT NOT NULL,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    );
    """)

    conn.commit()
    conn.close()


def insert_conversation(user_msg, assistant_msg):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO conversations
        (user_message, assistant_message)
        VALUES (?,?)
        """,
        (user_msg, assistant_msg),
    )

    conversation_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return conversation_id


def get_conversation(conversation_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM conversations WHERE id=?",
        (conversation_id,),
    )

    row = cursor.fetchone()

    conn.close()

    return row