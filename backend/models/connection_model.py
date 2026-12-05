from utils.db import get_db

def send_request(user1, user2, request_type):

    conn, cursor = get_db()

    cursor.execute("""
    INSERT INTO connections(user1, user2, status, request_type)
    VALUES (%s, %s, %s, %s)
    """, (user1, user2, "pending", request_type))

    conn.commit()
    conn.close()


def get_request_status(user1,user2):

    conn, cursor = get_db()

    cursor.execute("""
    SELECT * FROM connections
    WHERE user1=%s AND user2=%s
    """,(user1,user2))

    status = cursor.fetchone()

    conn.close()

    return status

def get_received_requests(username):

    conn, cursor = get_db()

    cursor.execute("""
    SELECT * FROM connections
    WHERE user2=%s AND status='pending'
    """,(username,))

    requests = cursor.fetchall()

    conn.close()

    return requests


def accept_request(request_id):

    conn, cursor = get_db()

    cursor.execute("""
    SELECT * FROM connections WHERE id=%s
    """,(request_id,))
    req = cursor.fetchone()
    cursor.execute("""
    UPDATE connections
    SET status='accepted'
    WHERE id=%s
    """, (request_id,))

    conn.commit()
    conn.close()

    return req


def reject_request(request_id):

    conn, cursor = get_db()

    cursor.execute("""
    SELECT * FROM connections WHERE id=%s
    """,(request_id,))
    req = cursor.fetchone()

    cursor.execute("""
    UPDATE connections
    SET status='rejected'
    WHERE id=%s
    """, (request_id,))

    conn.commit()
    conn.close()

    return req


def is_connected(user1,user2):

    conn, cursor = get_db()

    cursor.execute("""
    SELECT * FROM connections
    WHERE ((user1=%s AND user2=%s)
    OR (user1=%s AND user2=%s))
    AND status='accepted'
    """,(user1,user2,user2,user1))
    connection = cursor.fetchone()

    conn.close()

    return connection

def get_requested_mentors(username):

    conn, cursor = get_db()

    cursor.execute("""
    SELECT * FROM connections
    WHERE user1=%s
    """,(username,))
    mentors = cursor.fetchall()

    conn.close()

    return mentors