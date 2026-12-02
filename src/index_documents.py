from pathlib import Path
from src.database import get_connection
from src.ingestion import process_document
from src.embeddings import generate_embeddings
from src import config as c

def index_document(path):
    chunks = process_document(path)
    if not chunks:
        raise ValueError(f'Sin texto: {path}')
    rows = []
    for i in range(0,len(chunks),c.BATCH_SIZE):
        batch = chunks[i:i+c.BATCH_SIZE]
        vectors = generate_embeddings([x['text'] for x in batch])
        rows.extend((x['document'],x['location'],x['position'],x['start_word'],x['text'],v,c.EMBEDDING_MODEL) for x,v in zip(batch,vectors))
    # Reemplazo atómico: un fallo revierte la transacción.
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute('DELETE FROM chunks WHERE document = %s',(path.name,))
        cur.executemany('INSERT INTO chunks (document,location,position,start_word,content,embedding,embedding_model) VALUES (%s,%s,%s,%s,%s,%s,%s)',rows)
    print(f'{path.name}: {len(rows)} chunks indexados')

if __name__ == '__main__':
    for path in sorted(Path('documents').iterdir()):
        if path.is_file() and path.suffix.lower() in {'.pdf','.html','.txt'}:
            index_document(path)
