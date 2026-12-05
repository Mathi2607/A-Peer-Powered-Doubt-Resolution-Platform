from utils.db import get_db

def add_skill(skill, title, link):

    conn = get_db()

    conn.execute("""
    INSERT INTO skills(skill_name, title, link)
    VALUES(%s,%s,%s)
    """,(skill,title,link))

    conn.commit()
    conn.close()


def get_skills():

    conn, cursor = get_db()

    cursor.execute("""
    SELECT * FROM skills
    """)
    skills = cursor.fetchall()

    conn.close()

    return skills


def delete_skill(skill_id):

    conn, cursor = get_db()

    cursor.execute("""
    DELETE FROM skills
    WHERE id=%s
    """,(skill_id,))

    conn.commit()
    conn.close()