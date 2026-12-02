import psycopg
from pgvector.psycopg import register_vector
from src import config as c

def get_connection():
    conn = psycopg.connect(host=c.DB_HOST, port=c.DB_PORT, dbname=c.DB_NAME,
                           user=c.DB_USER, password=c.DB_PASSWORD)
    try:
        register_vector(conn)
    except Exception:
        conn.close()
        raise
    return conn
