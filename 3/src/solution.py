import psycopg


conn = psycopg.connect(
    host="127.0.0.1",
    port=5432,
    user="python_sql_user",
    password="python_sql_password",
    dbname="python_sql_db",
)


# BEGIN (write your solution here)
def batch_insert(conn, products):
    sql = "INSERT INTO products (name, price, quantity) VALUES (%s, %s, %s)"
    params = [
        (product["name"], product["price"], product["quantity"])
        for product in products
    ]
    with conn.cursor() as cur:
        cur.executemany(sql, params)


def get_all_products(conn):
    sql = "SELECT * FROM products ORDER BY price DESC"
    with conn.cursor() as cur:
        cur.execute(sql)
        return cur.fetchall()
# END
