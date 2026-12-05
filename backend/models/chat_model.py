from utils.db import get_db

def save_message(sender,receiver,message):

    conn, cursor = get_db()

    cursor.execute("""
    INSERT INTO chats(sender,receiver,message)
    VALUES(%s,%s,%s)""",(sender,receiver,message))

    conn.commit()
    conn.close()


def get_messages(user1,user2):
    conn, cursor = get_db()

    cursor.execute("""
    SELECT * FROM chats
    WHERE (sender=%s AND receiver=%s)
    OR (sender=%s AND receiver=%s)
    """,(user1,user2,user2,user1))
    msgs = cursor.fetchall()

    conn.close()

    return msgs


def get_chat_users(username):

    conn, cursor = get_db()

    cursor.execute("""

    SELECT DISTINCT
    CASE
        WHEN sender=%s THEN receiver
        ELSE sender
    END as chat_user
    FROM chats

    WHERE sender=%s OR receiver=%s

    """,(username,username,username))
    users = cursor.fetchall()

    conn.close()

    return users