import numpy as np
from google import genai
from google.genai import types
from functools import lru_cache
from src import config as c
from src.retry_utils import api_retry

@lru_cache(maxsize=1)
def get_client():
    if not c.GEMINI_API_KEY or c.GEMINI_API_KEY == 'colocar_api_key':
        raise ValueError('Configura GEMINI_API_KEY en .env')
    return genai.Client(api_key=c.GEMINI_API_KEY)

def normalize_vector(values):
    v = np.asarray(values,dtype=np.float32)
    norm = np.linalg.norm(v)
    if not np.isfinite(norm) or norm == 0 or v.shape != (c.EMBEDDING_DIM,):
        raise ValueError('Vector inválido')
    return v/norm

@api_retry
def generate_embeddings(texts, task_type='RETRIEVAL_DOCUMENT'):
    response = get_client().models.embed_content(model=c.EMBEDDING_MODEL, contents=texts,
        config=types.EmbedContentConfig(task_type=task_type,output_dimensionality=c.EMBEDDING_DIM))
    vectors = [normalize_vector(e.values) for e in response.embeddings]
    if len(vectors) != len(texts):
        raise ValueError('Cantidad de vectores inesperada')
    return vectors

def embed_question(question):
    return generate_embeddings([question], 'RETRIEVAL_QUERY')[0]
