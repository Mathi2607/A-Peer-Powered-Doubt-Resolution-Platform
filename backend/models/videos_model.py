from utils.db import get_db

def get_videos(skill):

    conn, cursor = get_db()

    cursor.execute("""
    SELECT * FROM skills
    WHERE skill_name LIKE %s
    """,('%'+skill+'%',))
    videos = cursor.fetchall()

    conn.close()

    return videos