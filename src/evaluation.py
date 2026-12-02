import json
from pathlib import Path
from src.generation import answer_question, NO_ANSWER

# Etiquetas manuales para el corpus de ejemplo, no para documentos añadidos.
QUESTIONS = [
 ('P1','¿Qué función cumple DNS?', ['dns.html']),
 ('P2','¿Para qué se utiliza DHCP?', ['dhcp.txt']),
 ('P3','¿Cuántos bits tiene una dirección IPv6?', ['ipv6.txt']),
 ('P4','¿Cómo difieren TCP y UDP en confiabilidad?', ['tcp.txt','udp.txt']),
 ('P5','¿Cómo se complementan DHCP y DNS?', ['dhcp.txt','dns.html']),
 ('P6','¿Cómo establece TCP una conexión?', ['tcp.txt']),
 ('P7','¿Cuál es el precio del examen CCNA?', []),
 ('P8','¿Quién creó Python?', [])]

def recall_at_k(expected,retrieved):
    expected=set(expected)
    return len(expected & set(retrieved))/len(expected) if expected else None

def evaluate():
    results=[]
    for qid,q,docs in QUESTIONS:
        r=answer_question(q,k=3)
        # Cada documento de ejemplo tiene exactamente un chunk.
        expected={(d,0) for d in docs}
        retrieved={(x['document'],x['position']) for x in r['retrieved']}
        results.append(dict(id=qid,question=q,expected_documents=docs,recall_at_3=recall_at_k(expected,retrieved),precision_at_3=len(expected & retrieved)/len(retrieved) if retrieved else 0,abstention_correct=(r['answer']==NO_ANSWER) if not docs else None,manual_grade=None,**r))
        print(qid,r['answer'])
    Path('evaluation_results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')

if __name__=='__main__':
    evaluate()
