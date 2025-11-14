import os
import time
from flask import Flask, jsonify, request
import psycopg2
from psycopg2.extras import RealDictCursor

DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("DB_NAME", "multicontainer_db")
DB_USER = os.getenv("DB_USER", "multicontainer_user")
DB_PASSWORD = os.getenv("DB_PASSWORD", "multicontainer_pass")

app = Flask(__name__)

def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        cursor_factory=RealDictCursor,
    )

def init_db():
    for _ in range(10):
        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute(
                "CREATE TABLE IF NOT EXISTS results ("
                "id SERIAL PRIMARY KEY,"
                "input_value INTEGER NOT NULL,"
                "processed_value INTEGER,"
                "status VARCHAR(20) NOT NULL DEFAULT 'pending',"
                "created_at TIMESTAMP DEFAULT NOW()"
                ");"
            )
            conn.commit()
            cur.close()
            conn.close()
            print("DB initialized")
            return
        except Exception as e:
            print("Waiting for DB...", e)
            time.sleep(3)
    print("Could not initialize DB after several attempts.")

@app.route("/")
def index():
    return jsonify({"message": "API de procesamiento de resultados funcionando"})

@app.route("/results", methods=["GET"])
def list_results():
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "SELECT id, input_value, processed_value, status, created_at FROM results ORDER BY id DESC"
        )
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return jsonify(rows)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/results", methods=["POST"])
def create_result():
    data = request.get_json() or {}
    value = data.get("value")
    if value is None:
        return jsonify({"error": "El campo 'value' es obligatorio"}), 400

    try:
        value_int = int(value)
    except (TypeError, ValueError):
        return jsonify({"error": "El campo 'value' debe ser un número entero"}), 400

    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO results (input_value, status) VALUES (%s, %s) "
            "RETURNING id, input_value, processed_value, status, created_at",
            (value_int, "pending"),
        )
        row = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()
        return jsonify(row), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=8000)
