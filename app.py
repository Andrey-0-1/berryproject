import sqlite3
from flask import Flask, jsonify

app = Flask(__name__)
DB_PATH = "test.db"


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/api/inventory", methods=["GET"])
def get_inventory():
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT id, item_type, brand, count, notes FROM inventory"
    ).fetchall()
    conn.close()

    items = [dict(row) for row in rows]
    return jsonify(items)


@app.route("/api/elever", methods=["GET"])
def get_elever():
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT id, item_type, brand, count, notes FROM inventory"
    ).fetchall()
    conn.close()

    return jsonify([dict(row) for row in rows])


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)