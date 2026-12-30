import psycopg


conn = psycopg.connect(
    host="127.0.0.1",
    port=5432,
    user="python_sql_user",
    password="python_sql_password",
    dbname="python_sql_db",
)


# BEGIN (write your solution here)
def add_movies(conn):
    movies = [
        ("Godfather", 1972, 175),
        ("The Green Mile", 1999, 189),
    ]
    sql = "INSERT INTO movies (title, release_year, duration) VALUES (%s, %s, %s)"
    with conn.cursor() as cur:
        cur.executemany(sql, movies)


def get_all_movies(conn):
    with conn.cursor() as cur:
        cur.execute("SELECT * FROM movies")
        return cur.fetchall()
# END
