
import os
import pymysql
from flask import Flask, render_template

app = Flask(__name__)

def get_db_connection():
    return pymysql.connect(
        host=os.environ.get("DB_HOST"),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD"),
        database=os.environ.get("DB_NAME"),
        port=int(os.environ.get("DB_PORT", 3306)),
        connect_timeout=5
    )

@app.route("/")
def home():
    db_status = "Not connected"

    try:
        connection = get_db_connection()
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
        connection.close()
        db_status = "Connected to AWS RDS MySQL"
    except Exception as error:
        app.logger.error("Database connection failed: %s", error)
        db_status = "Database connection failed"

    return render_template("index.html", db_status=db_status)

if __name__ == "__main__":
    app.run(debug=True)
