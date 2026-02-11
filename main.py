import mysql.connector

conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="akash",
    database="knowledge"
)

cursor=conn.cursor(dictionary=True)

def add_document(title, summary, content):
    query = """
        INSERT INTO documents (title, summary, content)
        VALUES (%s, %s, %s)
    """
    cursor.execute(query, (title, summary, content))
    conn.commit()


def search_keyword(keyword):
    query = """
        SELECT * FROM documents
        WHERE title LIKE %s OR content LIKE %s
    """
    like_pattern = f"%{keyword}%"
    cursor.execute(query, (like_pattern, like_pattern))
    return cursor.fetchall()


if __name__ == "__main__":
    add_document(
        "AI Systems",
        "Intro to AI knowledge systems",
        "This document explains how AI knowledge bases work."
    )

    results = search_keyword("AI")

    for row in results:
        print(row)
