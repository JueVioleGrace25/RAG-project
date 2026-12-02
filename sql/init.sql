CREATE EXTENSION IF NOT EXISTS vector;
CREATE TABLE IF NOT EXISTS chunks (
 id BIGSERIAL PRIMARY KEY,
 document TEXT NOT NULL,
 location TEXT NOT NULL,
 position INTEGER NOT NULL,
 start_word INTEGER NOT NULL,
 content TEXT NOT NULL,
 embedding VECTOR(768) NOT NULL,
 embedding_model TEXT NOT NULL,
 UNIQUE(document, position)
);
-- Búsqueda exacta por defecto. Activar solo tras medir:
-- CREATE INDEX chunks_hnsw ON chunks USING hnsw (embedding vector_cosine_ops);
