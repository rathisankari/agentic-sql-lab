import sqlite3
from database.setup_db import DB_PATH
def run_sql(sql):
    try:
        conn=sqlite3.connect(
            DB_PATH.resolve().as_uri() +"?mode=ro",
                    uri=True        )
        try:
            cur=conn.cursor()
            cur.execute(sql)
            rows=cur.fetchall()
            columns=[column[0] for column in cur.description]
            return {
                "ok": True,
                "columns": columns,
                "rows": rows
            }

        finally:
            conn.close()

    except Exception as e:
        return {
            "ok": False,
            "error": str(e)
        }
if __name__ == "__main__":

    queries = [
        "SELECT name FROM customers WHERE city = 'Trichy'",
        "SELEC name FROM customers",
        "SELECT * FROM employees",
        "SELECT salary FROM customers",
        "SELECT name FROM customers WHERE city = 'chennai'"
    ]

    for query in queries:
        print("Query:", query)
        print("Result:", run_sql(query))
        print()