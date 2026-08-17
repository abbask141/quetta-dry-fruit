import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()


def get_db_connection():

    host = os.getenv("MYSQLHOST")
    port = os.getenv("MYSQLPORT")
    user = os.getenv("MYSQLUSER")
    password = os.getenv("MYSQLPASSWORD")
    database = os.getenv("MYSQLDATABASE")

    print("===== MYSQL CONNECTION DEBUG =====")
    print("MYSQLHOST:", repr(host))
    print("MYSQLPORT:", repr(port))
    print("MYSQLUSER:", repr(user))
    print("MYSQLDATABASE:", repr(database))
    print("=================================")

    if not host:
        raise RuntimeError("MYSQLHOST is missing from Railway environment variables.")

    if not user:
        raise RuntimeError("MYSQLUSER is missing from Railway environment variables.")

    if not password:
        raise RuntimeError("MYSQLPASSWORD is missing from Railway environment variables.")

    if not database:
        raise RuntimeError("MYSQLDATABASE is missing from Railway environment variables.")

    connection = mysql.connector.connect(
        host=host,
        port=int(port or 3306),
        user=user,
        password=password,
        database=database
    )

    return connection