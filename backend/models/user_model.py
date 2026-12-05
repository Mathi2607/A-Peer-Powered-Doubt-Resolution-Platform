from utils.db import get_db

def create_user(username,email,phone,education,skill,password):

    conn, cursor = get_db()
    cursor.execute("""
    INSERT INTO users (username,email,phone,education,skill,password)
    VALUES (%s,%s,%s,%s,%s,%s)
    """,(username,email,phone,education,skill,password))
    conn.commit()
    conn.close()

def get_user(username,password):

    conn, cursor = get_db()
    cursor.execute("""
    SELECT * FROM users WHERE username=%s AND password=%s
    """,(username,password))
    user = cursor.fetchone()

    conn.close()
    return user

def get_all_users():

    conn, cursor = get_db()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    conn.close()
    return users

def search_users(skill):

    conn, cursor = get_db()
    cursor.execute("""
    SELECT * FROM users WHERE skill LIKE %s
    """,('%'+skill+'%',))
    users = cursor.fetchall()
    conn.close()
    return users

def get_user_by_username(username):

    conn, cursor = get_db()

    cursor.execute(
        "SELECT * FROM users WHERE username=%s",
        (username,)
    )
    user = cursor.fetchone()
    conn.close()

    return user

def delete_user(username):

    conn, cursor = get_db()

    cursor.execute("DELETE FROM chats WHERE sender=%s OR receiver=%s",(username,username))
    cursor.execute("DELETE FROM connections WHERE user1=%s OR user2=%s",(username,username))
    cursor.execute("DELETE FROM users WHERE username=%s",(username,))

    conn.commit()
    conn.close()

def update_profile(username,email,phone,education,skill):
    conn, cursor = get_db()
    cursor.execute("""
    UPDATE users
    SET email=%s, phone=%s, education=%s, skill=%s
    WHERE username=%s
    """,(email,phone,education,skill,username))
    conn.commit()
    conn.close()

def update_password(username,new_password):
    conn, cursor = get_db()
    cursor.execute("""
    UPDATE users
    SET password=%s
    WHERE username=%s
    """,(new_password,username))
    conn.commit()

    conn.close()