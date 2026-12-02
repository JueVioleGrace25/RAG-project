
# RAG Documental | Redes y Comunicaciones

![Python](https://img.shields.io/badge/Python-3.12-blue)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-17-336791)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED)
![Gemini](https://img.shields.io/badge/Google-Gemini-4285F4)
![pgvector](https://img.shields.io/badge/Database-pgvector-green)

## 1. Descripción

Prototipo académico de un sistema RAG (Retrieval-Augmented Generation) desarrollado en Python, PostgreSQL, pgvector y Google Gemini API.

El sistema permite procesar documentos, generar representaciones vectoriales, realizar búsquedas semánticas y construir respuestas fundamentadas en evidencia documental, incluyendo referencias a las fuentes utilizadas.

Su propósito es reducir el riesgo de alucinaciones y demostrar la aplicación práctica de conceptos de inteligencia artificial, representación del conocimiento y algoritmos de búsqueda.

### Características principales

- Procesamiento de documentos PDF, HTML y TXT.
- Limpieza y segmentación de contenido.
- Generación de embeddings mediante Gemini.
- Almacenamiento vectorial en PostgreSQL con pgvector.
- Recuperación mediante similitud coseno.
- Generación de respuestas con referencias documentales.
- Abstención ante información insuficiente.
- Evaluación de recuperación y generación.
- Gestión de credenciales mediante variables de entorno.

No utiliza LangChain ni requiere entrenamiento de modelos.

## 2. Arquitectura

```mermaid
flowchart TD
    A[Documentos PDF / HTML / TXT] --> B[Extracción y limpieza]
    B --> C[Chunks y metadatos]
    C --> D[Gemini Embeddings]
    D --> E[(PostgreSQL + pgvector)]
    Q[Pregunta del usuario] --> V[Embedding de consulta]
    V --> E
    E --> R[Top K fragmentos]
    R --> P[Prompt con contexto y referencias]
    Q --> P
    P --> G[Gemini 3.5 Flash-Lite]
    G --> S[Respuesta y fuentes citadas]
```

El sistema se divide en dos procesos principales:

1. **Indexación:** procesamiento, vectorización y almacenamiento de documentos.
2. **Consulta:** recuperación semántica y generación de respuestas fundamentadas.

## 3. Tecnologías utilizadas

| Tecnología | Responsabilidad |
|---|---|
| Python 3.12 | Lógica principal del sistema |
| PostgreSQL 17 | Almacenamiento persistente |
| pgvector | Almacenamiento y búsqueda vectorial |
| Docker Compose | Gestión de la infraestructura |
| Gemini Embedding 001 | Generación de embeddings |
| Gemini 3.5 Flash-Lite | Generación de respuestas |
| Psycopg 3 | Conexión con PostgreSQL |
| PyMuPDF | Procesamiento de PDF |
| BeautifulSoup | Procesamiento de HTML |
| NumPy | Normalización vectorial |
| Tenacity | Gestión de reintentos |
| python-dotenv | Variables de entorno |

## 4. Requisitos e instalación

### Requisitos previos

- Python 3.12.
- Docker Desktop con Docker Compose.
- WSL 2 habilitado en Windows, si Docker utiliza este motor.
- Visual Studio Code (opcional).
- Conexión a internet.
- API Key de Google Gemini.

Obtener una API Key en:

https://aistudio.google.com/apikey

### Instalación en Windows

Abrir PowerShell en la carpeta raíz del proyecto:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Si PowerShell bloquea la activación del entorno virtual:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Este cambio de permisos solamente afecta a la sesión actual de PowerShell.

### Instalación en Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

### Configuración de variables de entorno

Editar el archivo `.env`:

```env
DB_HOST=localhost
DB_PORT=5433
DB_NAME=rag_db
DB_USER=rag_user
DB_PASSWORD=tu_contrasena_local

GEMINI_API_KEY=tu_api_key

EMBEDDING_MODEL=gemini-embedding-001
GENERATION_MODEL=gemini-3.5-flash-lite
```

El puerto publicado en `docker-compose.yml` debe coincidir con `DB_PORT`:

```yaml
ports:
  - "127.0.0.1:5433:5432"
```

El puerto interno de PostgreSQL continúa siendo 5432.

Nunca publicar el archivo `.env` ni compartir las credenciales reales. El archivo `.env.example` funciona como plantilla de configuración.

La disponibilidad de los modelos y sus cuotas gratuitas depende de las condiciones vigentes de Google y del proyecto asociado a la API Key.

## 5. Ejecución del sistema

### Paso 1. Levantar PostgreSQL

Iniciar Docker Desktop y ejecutar:

```bash
docker compose up -d
```

Verificar el estado del contenedor:

```bash
docker compose ps
```

Esperar hasta que PostgreSQL se encuentre en estado `healthy`.

### Paso 2. Verificar pgvector

```bash
docker compose exec postgres psql -U rag_user -d rag_db -c "SELECT extname FROM pg_extension WHERE extname='vector';"
```

La consulta debe mostrar la extensión `vector`.

### Paso 3. Indexar los documentos

```bash
python -m src.index_documents
```

Este proceso realiza:

1. Lectura de los documentos.
2. Extracción y limpieza del texto.
3. Segmentación en chunks.
4. Generación de embeddings.
5. Almacenamiento en PostgreSQL.

### Paso 4. Iniciar el sistema RAG

```bash
python -m src.main
```

El sistema permite realizar preguntas desde la terminal y consultar las fuentes citadas en las respuestas.

### Ejemplos de consultas

| Pregunta | Comportamiento esperado |
|---|---|
| ¿Cuántos bits tiene una dirección IPv6? | Responder 128 bits con evidencia documental |
| ¿Qué función cumple DNS? | Recuperar información sobre resolución de nombres |
| ¿Cómo se complementan DHCP y DNS? | Combinar información de diferentes documentos |
| ¿Qué diferencias existen entre TCP y UDP? | Comparar ambos protocolos |
| ¿Cuál es el precio del examen CCNA? | Abstenerse por falta de evidencia |

Para finalizar el programa, escribir:

```text
salir
```

Para detener los contenedores sin eliminar los datos:

```bash
docker compose down
```

No utilizar `docker compose down -v` salvo que se desee eliminar completamente la base de datos.

## 6. Estructura del proyecto

```text
rag-project/
├── documents/
│   ├── tcp.txt
│   ├── udp.txt
│   ├── dns.html
│   ├── dhcp.txt
│   └── ipv6.txt
├── sql/
│   └── init.sql
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── database.py
│   ├── ingestion.py
│   ├── embeddings.py
│   ├── index_documents.py
│   ├── retrieval.py
│   ├── generation.py
│   ├── retry_utils.py
│   ├── evaluation.py
│   └── main.py
├── tests/
│   └── test_ingestion.py
├── .env.example
├── .gitignore
├── docker-compose.yml
├── requirements.txt
└── README.md
```

### Responsabilidad de los módulos

| Archivo | Responsabilidad |
|---|---|
| docker-compose.yml | Infraestructura y persistencia |
| sql/init.sql | Extensión y esquema vectorial |
| documents/ | Corpus documental |
| config.py | Configuración centralizada |
| database.py | Conexión con PostgreSQL |
| ingestion.py | Extracción, limpieza y segmentación |
| embeddings.py | Generación y normalización vectorial |
| index_documents.py | Indexación por lotes |
| retrieval.py | Recuperación semántica mediante SQL |
| generation.py | Construcción del prompt, generación y citas |
| retry_utils.py | Reintentos exponenciales |
| evaluation.py | Evaluación del sistema |
| main.py | Interfaz interactiva de consola |
| tests/ | Pruebas unitarias |

## 7. Decisiones técnicas

### 7.1. Infraestructura

PostgreSQL se ejecuta mediante una imagen Docker con soporte para pgvector.

La extensión se habilita mediante:

```sql
CREATE EXTENSION IF NOT EXISTS vector;
```

El volumen de Docker permite conservar los documentos indexados después de detener los contenedores.

La aplicación Python se ejecuta localmente y se conecta a PostgreSQL mediante localhost.

### 7.2. Extracción y limpieza

El sistema admite:

- PDF digitales mediante PyMuPDF.
- HTML mediante BeautifulSoup.
- TXT mediante lectura UTF-8.

Se eliminan espacios innecesarios, elementos HTML irrelevantes y determinados encabezados y pies de página repetidos.

La limpieza utiliza reglas heurísticas. No incluye reconocimiento óptico de caracteres (OCR).

### 7.3. Segmentación documental

| Parámetro | Valor inicial |
|---|---:|
| Tamaño del chunk | 250 palabras |
| Overlap | 50 palabras |
| Porcentaje de overlap | 20% |

El overlap conserva parte del contexto entre fragmentos consecutivos y reduce la pérdida de información en los límites de segmentación.

Los chunks no cruzan páginas de PDF para facilitar la identificación de las fuentes.

Estos valores son configurables y deben ajustarse según las características del corpus.

### 7.4. Embeddings

Se utiliza el modelo `gemini-embedding-001`.

| Parámetro | Valor |
|---|---|
| Dimensiones | 768 |
| Normalización | L2 |
| Indexación | RETRIEVAL_DOCUMENT |
| Consultas | RETRIEVAL_QUERY |

Cada vector se almacena junto con el contenido original y sus metadatos:

- Documento de procedencia.
- Ubicación.
- Posición del fragmento.
- Posición inicial de palabras.
- Modelo de embeddings utilizado.

Cambiar el modelo de embeddings requiere reindexar los documentos. Cambiar sus dimensiones también requiere modificar el esquema vectorial.

### 7.5. Recuperación semántica

La búsqueda utiliza distancia coseno mediante el operador `<=>` de pgvector.

La lógica principal de ordenamiento es:

```sql
ORDER BY embedding <=> %s
LIMIT %s
```

La similitud se calcula mediante:

```text
Similitud coseno = 1 - distancia coseno
```

Se utiliza búsqueda exacta debido al tamaño reducido del corpus.

Para colecciones documentales mayores pueden considerarse índices aproximados:

- **HNSW:** búsqueda mediante grafos jerárquicos.
- **IVFFlat:** agrupación de vectores en regiones.

Con vectores normalizados, la similitud coseno, el producto interno y la distancia euclidiana inducen teóricamente el mismo orden de recuperación.

### 7.6. Generación de respuestas

Se utiliza el modelo:

```text
gemini-3.5-flash-lite
```

Los fragmentos recuperados se incorporan al prompt junto con la pregunta y sus identificadores documentales.

El modelo recibe instrucciones para:

- Responder utilizando únicamente el contexto recuperado.
- Incluir referencias como [F1] y [F2].
- Evitar afirmaciones sin respaldo documental.
- Abstenerse cuando la evidencia sea insuficiente.

Respuesta esperada ante información insuficiente:

> No dispongo de información suficiente en el corpus documental para responder esta pregunta.

La validación comprueba la existencia de las referencias, pero no garantiza que estas respalden semánticamente todas las afirmaciones.

### 7.7. Gestión de cuotas y errores

| Parámetro | Valor |
|---|---:|
| Tamaño del lote de embeddings | 16 |
| Máximo de intentos | 5 |
| Estrategia | Espera exponencial con jitter |

Los reintentos se aplican ante errores temporales de disponibilidad y límites de solicitudes, como HTTP 429 y determinados errores 5xx.

Esta estrategia no resuelve cuotas diarias agotadas ni modelos descontinuados.

## 8. Corpus documental

El proyecto incluye cinco documentos didácticos originales en español, fundamentados en estándares públicos de redes y comunicaciones.

| Documento | Tema | Referencia |
|---|---|---|
| tcp.txt | Transmission Control Protocol | RFC 9293 |
| udp.txt | User Datagram Protocol | RFC 768 |
| dns.html | Domain Name System | RFC 1034 |
| dhcp.txt | Dynamic Host Configuration Protocol | RFC 2131 |
| ipv6.txt | Internet Protocol Version 6 | RFC 8200 |

Los documentos son resúmenes académicos, no reproducciones completas de los RFC.

El corpus puede ampliarse incorporando documentos públicos autorizados en la carpeta `documents/` y ejecutando nuevamente la indexación.

## 9. Evaluación

### Pruebas unitarias

```bash
python -m unittest discover -s tests -v
```

Estas pruebas verifican funcionalidades de procesamiento documental sin consumir la API de Gemini.

### Evaluación del sistema RAG

```bash
python -m src.evaluation
```

La evaluación requiere PostgreSQL activo, documentos indexados y una API Key válida.

El sistema genera un archivo:

```text
evaluation_results.json
```

Se incluyen ocho preguntas:

- Cuatro preguntas directas.
- Dos preguntas que requieren combinar información.
- Dos preguntas fuera del corpus.

### Métricas

| Métrica | Descripción |
|---|---|
| Recall@K | Proporción de fragmentos relevantes recuperados |
| Precision@K | Proporción de resultados recuperados que son relevantes |
| Exactitud | Corrección de la respuesta |
| Fundamentación | Respaldo mediante evidencia documental |
| Citas | Correspondencia entre afirmaciones y referencias |
| Abstención | Capacidad de reconocer información insuficiente |

La evaluación utiliza K=3 para distinguir resultados en el corpus reducido.

El valor de K utilizado por la consola puede modificarse en `src/config.py`.

Para preguntas sin fragmentos relevantes, Recall@K no está definido y debe evaluarse la capacidad de abstención.

La revisión manual puede utilizar una escala de 0 a 2 puntos por criterio y registrar los resultados en `manual_grade`.

No deben presentarse resultados simulados como mediciones reales.

## 10. Limitaciones y mejoras futuras

### Limitaciones actuales

- Corpus documental reducido.
- Dependencia de la disponibilidad de Gemini API.
- Posibles errores de recuperación semántica.
- Ausencia de un umbral mínimo de relevancia.
- Validación semántica limitada de las citas.
- Procesamiento exclusivo de PDF con texto digital.
- Posibles alucinaciones pese a las restricciones del prompt.
- Aplicación Python ejecutada fuera de Docker.

La similitud semántica no garantiza que un fragmento contenga la respuesta solicitada.

### Mejoras futuras

- Implementar filtros de relevancia.
- Incorporar técnicas de reranking.
- Ampliar el corpus documental.
- Evaluar diferentes tamaños de chunks y valores de K.
- Incorporar índices HNSW para grandes volúmenes.
- Implementar una interfaz web.
- Contenerizar la aplicación Python.
- Automatizar la indexación y el inicio mediante un solo comando.
- Fijar versiones de dependencias previamente verificadas.

## 11. Seguridad y privacidad

Las credenciales se administran mediante variables de entorno.

El archivo `.env` no debe incluirse en el repositorio.

Tampoco deben publicarse:

- Entornos virtuales.
- Archivos temporales de Python.
- API Keys.
- Contraseñas.
- Documentos personales o confidenciales.

Aunque PostgreSQL se ejecuta localmente, las preguntas y los fragmentos enviados a Gemini se procesan mediante servicios externos.

Google puede utilizar información enviada mediante determinados servicios gratuitos para mejorar sus productos, según sus términos y condiciones regionales.

Consultar:

- [Términos de Gemini API](https://ai.google.dev/gemini-api/terms)
- [Precios y disponibilidad](https://ai.google.dev/gemini-api/docs/pricing)
- [Límites de solicitudes](https://ai.google.dev/gemini-api/docs/rate-limits)

Se recomienda utilizar exclusivamente documentos públicos autorizados.

## 12. Solución de problemas

| Problema | Solución |
|---|---|
| Docker no conecta | Iniciar Docker Desktop |
| WSL deshabilitado | Habilitar WSL 2 si Docker utiliza este motor |
| Puerto 5432 ocupado o reservado | Utilizar 5433 y actualizar DB_PORT |
| Variables DB_USER o DB_PASSWORD ausentes | Crear y configurar el archivo .env |
| PowerShell bloquea el entorno virtual | Aplicar ExecutionPolicy Bypass a la sesión |
| PostgreSQL no está listo | Esperar el estado healthy |
| Error 400 | Revisar parámetros y configuración |
| Error 401/403 | Verificar credenciales y permisos |
| Error 404 NOT_FOUND | Comprobar la disponibilidad del modelo |
| Error 429 | Revisar cuotas y frecuencia de solicitudes |
| Error 503 | Esperar y reintentar |
| PDF sin texto | Utilizar PDF digital |
| Respuestas lentas | Revisar conexión, latencia y reintentos |
| Citas irrelevantes | Revisar recuperación, chunks y prompt |

### Modelo generativo no disponible

Si aparece un error relacionado con `gemini-2.5-flash-lite`, actualizar el archivo `.env`:

```env
GENERATION_MODEL=gemini-3.5-flash-lite
```

Este cambio no requiere reindexar los documentos, siempre que se conserve el mismo modelo de embeddings.

### Extensión o tabla ausente

```bash
docker compose exec postgres psql -U rag_user -d rag_db -f /docker-entrypoint-initdb.d/init.sql
```

### Consultar los registros de PostgreSQL

```bash
docker compose logs postgres
```

### Verificar los vectores almacenados

```bash
docker compose exec postgres psql -U rag_user -d rag_db
```

Ejecutar:

```sql
SELECT
    document,
    position,
    vector_dims(embedding) AS dimensiones
FROM chunks
ORDER BY document;
```

Para salir de PostgreSQL:

```text
\q
```

La reindexación reemplaza los fragmentos de cada documento por nombre dentro de una transacción. No elimina automáticamente los documentos retirados de la carpeta.

## 13. Lista de verificación

- [ ] Docker y PostgreSQL funcionando correctamente.
- [ ] Extensión pgvector habilitada.
- [ ] Variables de entorno configuradas.
- [ ] Conexión Python con PostgreSQL.
- [ ] Documentos procesados e indexados.
- [ ] Embeddings de 768 dimensiones almacenados.
- [ ] Recuperación mediante distancia coseno.
- [ ] Generación de respuestas con referencias.
- [ ] Abstención ante información insuficiente.
- [ ] Pruebas unitarias ejecutadas.
- [ ] Evaluación de las ocho preguntas.
- [ ] Credenciales excluidas del repositorio.

## 14. Referencias

- [Documentación de pgvector](https://github.com/pgvector/pgvector)
- [Gemini API - Embeddings](https://ai.google.dev/gemini-api/docs/embeddings)
- [Gemini API - Generación de texto](https://ai.google.dev/gemini-api/docs/text-generation)
- [Docker Compose](https://docs.docker.com/compose/)
- [Psycopg 3](https://www.psycopg.org/psycopg3/docs/)
- [RFC Editor](https://www.rfc-editor.org/)
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)

---

## Contexto académico

Proyecto desarrollado con fines educativos para demostrar la integración de modelos de inteligencia artificial, bases de datos vectoriales, recuperación semántica y generación aumentada por recuperación.

**Universidad Tecnológica de Pereira (UTP)**

Ingeniería de Sistemas y Computación — 2026.

**Estado del proyecto:** prototipo académico con ejecución local. La evaluación integral y la reproducibilidad deben verificarse antes de su entrega definitiva.
