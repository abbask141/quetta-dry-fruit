
import mysql.connector
import os
from dotenv import load_dotenv
from urllib.parse import urlparse

load_dotenv()


def get_db_connection():

    mysql_url = os.getenv("MYSQL_URL")

    if not mysql_url:
        raise RuntimeError("MYSQL_URL is missing from Railway environment variables.")

    url = urlparse(mysql_url)

    connection = mysql.connector.connect(
        host=url.hostname,
        port=url.port or 3306,
        user=url.username,
        password=url.password,
        database=url.path.lstrip("/")
    )

    return connection

