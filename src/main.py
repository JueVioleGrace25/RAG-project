from src.generation import answer_question

def main():
    print('RAG de redes y comunicaciones (salir para terminar)')
    while True:
        try:
            question = input('\nPregunta: ').strip()
        except (EOFError, KeyboardInterrupt):
            break
        if question.lower() == 'salir':
            break
        try:
            result = answer_question(question)
            print(result['answer'])
            for ref,s in result['sources'].items():
                print(f"[{ref}] {s['document']} | {s['location']} | chunk {s['position']}\n{s['content']}")
        except Exception as e:
            print(f"Error: {type(e).__name__}")
            print(f"Detalle: {e}")

if __name__ == '__main__':
    main()
