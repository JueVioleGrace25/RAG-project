from psycopg.rows import dict_row
from src.database import get_connection
from src.embeddings import embed_question
from src import config as c

def retrieve_chunks(question,k=c.TOP_K):
    if k < 1:
        raise ValueError('K debe ser positivo')
    vector = embed_question(question)
    with get_connection() as conn, conn.cursor(row_factory=dict_row) as cur:
        # Menor distancia coseno = mayor similitud.
        cur.execute('''SELECT id,document,location,position,content,
            1-(embedding <=> %s) AS similarity FROM chunks
            WHERE embedding_model=%s ORDER BY embedding <=> %s LIMIT %s''',
            (vector,c.EMBEDDING_MODEL,vector,k))
        return cur.fetchall()
