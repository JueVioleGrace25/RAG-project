import os
from dotenv import load_dotenv
load_dotenv()

DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_PORT = int(os.getenv('DB_PORT', '5433'))
DB_NAME = os.getenv('DB_NAME', 'rag_db')
DB_USER = os.getenv('DB_USER', 'rag_user')
DB_PASSWORD = os.getenv('DB_PASSWORD', '')

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', '')
EMBEDDING_MODEL = os.getenv('EMBEDDING_MODEL', 'gemini-embedding-001')
GENERATION_MODEL = os.getenv('GENERATION_MODEL', 'gemini-3.5-flash-lite')

EMBEDDING_DIM = 768
CHUNK_SIZE = 250
CHUNK_OVERLAP = 50
TOP_K = 3
BATCH_SIZE = 16