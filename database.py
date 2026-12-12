import sqlite3

def create_database():
    conn = sqlite3.connect("news.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS news(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT UNIQUE,
        source TEXT,
        published TEXT,
        url TEXT
    )
    """)

    conn.commit()
    conn.close()


def insert_news(news):
    conn = sqlite3.connect("news.db")
    cur = conn.cursor()

    for item in news:
        try:
            cur.execute("""
            INSERT INTO news(title,source,published,url)
            VALUES(?,?,?,?)
            """,
            (
                item["title"],
                item["source"],
                item["publishedAt"],
                item["url"]
            ))
        except:
            pass

    conn.commit()
    conn.close()


def search_news(keyword):
    conn = sqlite3.connect("news.db")
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM news WHERE title LIKE ?",
        ('%'+keyword+'%',)
    )

    rows = cur.fetchall()

    conn.close()

    return rows