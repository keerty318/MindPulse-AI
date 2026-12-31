import os
import certifi
import mysql.connector
from dotenv import load_dotenv
from flask import g
from werkzeug.local import LocalProxy

load_dotenv()


def get_db():

    if "db" not in g:

        host = os.getenv("DB_HOST", "localhost")

        config = {
            "host": host,
            "port": int(os.getenv("DB_PORT", 3306)),
            "user": os.getenv("DB_USER"),
            "password": os.getenv("DB_PASSWORD"),
            "database": os.getenv("DB_NAME")
        }

        if host.endswith(".tidbcloud.com"):
            config.update({
                "ssl_ca": certifi.where(),
                "ssl_verify_cert": True,
                "ssl_verify_identity": True
            })

        g.db = mysql.connector.connect(**config)

    return g.db


def get_cursor():

    if "cursor" not in g:
        g.cursor = get_db().cursor(
            dictionary=True,
            buffered=True
        )

    return g.cursor


def close_db(error=None):

    cur = g.pop("cursor", None)
    db = g.pop("db", None)

    try:
        if cur is not None:
            cur.close()
    finally:
        if db is not None:
            db.close()


connection = LocalProxy(get_db)
cursor = LocalProxy(get_cursor)