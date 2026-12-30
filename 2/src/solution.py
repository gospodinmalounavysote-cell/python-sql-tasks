import psycopg


conn = psycopg.connect(
    host="127.0.0.1",
    port=5432,
    user="python_sql_user",
    password="python_sql_password",
    dbname="python_sql_db",
)


# BEGIN (write your solution here)
def make_cars_table(conn):
    sql = """
    CREATE TABLE cars (
        id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
        brand VARCHAR(255),
        model VARCHAR(255)
    )
    """
    with conn.cursor() as cur:
        cur.execute(sql)


def populate_cars_table(conn, cars):
    sql = "INSERT INTO cars (brand, model) VALUES (%s, %s)"
    with conn.cursor() as cur:
        cur.executemany(sql, cars)


def get_all_cars(conn):
    sql = "SELECT * FROM cars ORDER BY brand ASC"
    with conn.cursor() as cur:
        cur.execute(sql)
        return cur.fetchall()
# END
