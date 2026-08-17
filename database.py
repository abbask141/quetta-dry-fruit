import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()


def get_db_connection():
    connection = mysql.connector.connect(
        host=os.getenv("MYSQLHOST") or os.getenv("DB_HOST") or "localhost",
        port=int(os.getenv("MYSQLPORT") or os.getenv("DB_PORT") or 3306),
        user=os.getenv("MYSQLUSER") or os.getenv("DB_USER") or "root",
        password=os.getenv("MYSQLPASSWORD") or os.getenv("DB_PASSWORD"),
        database=os.getenv("MYSQLDATABASE") or os.getenv("DB_NAME") or "quetta_dry_fruit"
    )

    return connection