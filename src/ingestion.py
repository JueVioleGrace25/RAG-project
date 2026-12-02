from pathlib import Path
from collections import Counter
import re
import pymupdf
from bs4 import BeautifulSoup
from src.config import CHUNK_SIZE, CHUNK_OVERLAP

def read_document(path):
    path = Path(path)
    ext = path.suffix.lower()
    if ext == '.pdf':
        with pymupdf.open(path) as doc:
            return [(f'página {i+1}', p.get_text(sort=True)) for i,p in enumerate(doc)]
    if ext == '.html':
        soup = BeautifulSoup(path.read_text(encoding='utf-8'), 'html.parser')
        for tag in soup.select('script, style, nav, footer, header'):
            tag.decompose()
        articles = soup.find_all('article')
        return [(f'artículo {i+1}', a.get_text(' ')) for i,a in enumerate(articles)] if articles else [('documento completo', soup.get_text(' '))]
    if ext == '.txt':
        return [('documento completo', path.read_text(encoding='utf-8'))]
    raise ValueError('Formato no soportado')

def remove_repeated_margins(pages):
    if len(pages) < 3:
        return pages
    counts = Counter()
    for _, text in pages:
        lines = text.splitlines()
        counts.update({x.strip() for x in lines[:2]+lines[-2:] if x.strip()})
    repeated = {x for x,n in counts.items() if n >= .6*len(pages)}
    return [(loc, '\n'.join(x for i,x in enumerate(lines) if not ((i<2 or i>=len(lines)-2) and x.strip() in repeated))) for loc,text in pages for lines in [text.splitlines()]]

def clean_text(text):
    return re.sub(r'\s+', ' ', text).strip()

def split_into_chunks(text, size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    if not 0 <= overlap < size:
        raise ValueError('Solapamiento inválido')
    words = text.split()
    result = []
    for start in range(0,len(words),size-overlap):
        result.append({'text':' '.join(words[start:start+size]), 'start_word':start})
        if start+size >= len(words):
            break
    return result

def process_document(path):
    path = Path(path)
    sections = read_document(path)
    if path.suffix.lower() == '.pdf':
        sections = remove_repeated_margins(sections)
    result = []
    for location, text in sections:
        for chunk in split_into_chunks(clean_text(text)):
            result.append(dict(chunk, document=path.name, location=location, position=len(result)))
    return result
