from flask import Flask, request, jsonify
import psycopg2
import os

app = Flask(__name__)

# Get NeonDB connection string from environment variable
DATABASE_URL = os.getenv("DATABASE_URL")

def get_db_connection():
    return psycopg2.connect(DATABASE_URL)

@app.route("/")
def home():
    return "Hello from Flask + NeonDB!"

@app.route("/init-db")
def init_db():
    conn = get_db_connection()
    cur = conn.cursor()
    # Create a test table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            name TEXT NOT NULL
        );
    """)
    conn.commit()
    cur.close()
    conn.close()
    return "Database initialized!"

@app.route("/add-user", methods=["POST"])
def add_user():
    name = request.json.get("name")
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO users (name) VALUES (%s) RETURNING id;", (name,))
    user_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"id": user_id, "name": name})

@app.route("/users")
def get_users():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, name FROM users;")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify([{"id": row[0], "name": row[1]} for row in rows])

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
