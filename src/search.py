import os
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_postgres import PGVector

# Carrega as chaves do .env
load_dotenv()

def buscar_documentos(query: str, k: int = 10):
    # Usa o mesmo modelo de embedding que usamos na ingestão
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    connection_string = os.getenv("DATABASE_URL")
    
    # Conecta ao banco já existente
    vector_store = PGVector(
        embeddings=embeddings,
        collection_name="meus_documentos",
        connection=connection_string,
        use_jsonb=True,
    )
    
    # Executa a busca por similaridade e retorna o score
    print(f"\nBuscando...")
    resultados = vector_store.similarity_search_with_score(query, k=k)
    return resultados