import sqlite3
import time
import random
import time_converter

db_name = "data.db"

def create_tables():
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    with open("SQL/schema_tables.sql", encoding="utf-8") as f:
        cursor.executescript(f.read())

    conn.commit()
    conn.close()


def register_user(name):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    with open("SQL/schema_reg_user.sql", encoding="utf-8") as f:
        query = f.read()

    cursor.execute(query, (name,))
    conn.commit()
    conn.close()


def get_user_id(cursor, nickname):
    with open("SQL/schema_get_user_id.sql", encoding="utf-8") as f:
        query = f.read()

    cursor.execute(query, (nickname,))
    row = cursor.fetchone()

    if row is None:
        raise ValueError(f"User '{nickname}' not found")

    return row[0]   # ⬅️ ОЦЕ ГОЛОВНЕ


def send_message(sender, receiver, message):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    sender_id = get_user_id(cursor, sender)
    receiver_id = get_user_id(cursor, receiver)

    with open("SQL/schema_send_msg.sql", encoding="utf-8") as f:
        query = f.read()

    cursor.execute(
        query,
        (sender_id, receiver_id, message, int(time.time()))
    )

    conn.commit()
    conn.close()

def get_messages(user):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    user_id = get_user_id(cursor, user)
    
    with open("SQL/schema_get_message.sql", encoding="utf-8") as f:
        query = f.read()
    
    cursor.execute(query, (user_id,))
    msgs = cursor.fetchall()

    conn.commit()
    conn.close()
    
    return [
        (sender, text, time_converter.human_time(int(ts)))
        for sender, text, ts in msgs
    ]   


# ---- TEST ----
create_tables()

for i in range(10):
    register_user(f"test{i}")

for i in range(10):
    send_message(f"test{random.randint(0, 9)}", f"test{random.randint(0, 9)}", "Hello!")

print(get_messages("test5"))