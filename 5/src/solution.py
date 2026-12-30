import psycopg
from psycopg.rows import dict_row


conn = psycopg.connect(
    host="127.0.0.1",
    port=5432,
    user="python_sql_user",
    password="python_sql_password",
    dbname="python_sql_db",
    row_factory=dict_row,
)


# BEGIN (write your solution here)


def create_post(conn, post):
    sql = """
    INSERT INTO posts (title, content, author_id)
    VALUES (%s, %s, %s)
    RETURNING id
    """
    with conn.cursor(row_factory=dict_row) as cur:
        cur.execute(sql, (post["title"], post["content"], post["author_id"]))
        return cur.fetchone()["id"]


def add_comment(conn, comment):
    sql = """
    INSERT INTO comments (post_id, author_id, content)
    VALUES (%s, %s, %s)
    RETURNING id
    """
    with conn.cursor(row_factory=dict_row) as cur:
        cur.execute(
            sql,
            (comment["post_id"], comment["author_id"], comment["content"]),
        )
        return cur.fetchone()["id"]


def get_latest_posts(conn, count):
    posts_sql = """
    SELECT id, title, content, author_id, created_at
    FROM posts
    ORDER BY created_at DESC, id DESC
    LIMIT %s
    """
    comments_sql = """
    SELECT id, post_id, author_id, content, created_at
    FROM comments
    WHERE post_id = %s
    ORDER BY created_at ASC, id ASC
    """
    with conn.cursor(row_factory=dict_row) as cur:
        cur.execute(posts_sql, (count,))
        posts = cur.fetchall()

        for post in posts:
            cur.execute(comments_sql, (post["id"],))
            post["comments"] = cur.fetchall()

    return posts
# END
