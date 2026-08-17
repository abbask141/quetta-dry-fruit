import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()


def get_db_connection():

    print("===== DATABASE DEBUG =====")
    print("DB_HOST:", repr(os.getenv("DB_HOST")))
    print("DB_PORT:", repr(os.getenv("DB_PORT")))
    print("DB_USER:", repr(os.getenv("DB_USER")))
    print("DB_NAME:", repr(os.getenv("DB_NAME")))
    print("==========================")

    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT") or 3306),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    return connection