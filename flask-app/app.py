from flask import Flask
import psycopg2
import os

app = Flask(__name__)

def get_connection():
    return psycopg2.connect(
        host=os.environ.get("DB_HOST", "postgres"),
        database=os.environ.get("DB_NAME", "ztna_db"),
        user=os.environ.get("DB_USER", "ztna_user"),
        password=os.environ.get("DB_PASSWORD", "SecurePass2026!")
    )

@app.route("/")
def home():
    return "Flask app is running with PostgreSQL!"

@app.route("/db")
def test_db():
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT version();")
        db_version = cur.fetchone()
        cur.close()
        conn.close()
        return f"Connected to PostgreSQL: {db_version[0]}"
    except Exception as e:
        return f"Database connection error: {str(e)}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
