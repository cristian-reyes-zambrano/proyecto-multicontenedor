import os
import time
import psycopg2

DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("DB_NAME", "multicontainer_db")
DB_USER = os.getenv("DB_USER", "multicontainer_user")
DB_PASSWORD = os.getenv("DB_PASSWORD", "multicontainer_pass")

def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
    )

def process_pending_results():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, input_value FROM results WHERE status = 'pending'")
    rows = cur.fetchall()
    for result_id, input_value in rows:
        processed_value = input_value * 2
        cur.execute(
            "UPDATE results SET processed_value = %s, status = %s WHERE id = %s",
            (processed_value, "done", result_id),
        )
    conn.commit()
    cur.close()
    conn.close()

if __name__ == "__main__":
    time.sleep(10)
    while True:
        try:
            process_pending_results()
        except Exception as e:
            print("Error procesando resultados:", e)
        time.sleep(5)
