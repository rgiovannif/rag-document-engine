import os
import time
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_postgres import PGVector

# Carrega as variáveis de ambiente do arquivo .env (API Key e DATABASE_URL)
load_dotenv()

def main():
    print("Iniciando o processo de ingestão...")

    # 1. Carregar o PDF
    pdf_path = "document.pdf"
    if not os.path.exists(pdf_path):
        print(f"Erro: O arquivo '{pdf_path}' não foi encontrado na raiz do projeto.")
        return
        
    loader = PyPDFLoader(pdf_path)
    documentos = loader.load()
    print(f"PDF carregado com sucesso. Total de páginas: {len(documentos)}")

    # 2. Dividir o texto em chunks (1000 caracteres, 150 de overlap)
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150
    )
    chunks = text_splitter.split_documents(documentos)
    print(f"Texto dividido em {len(chunks)} chunks.")

    # 3. Configurar o modelo de Embeddings do Gemini
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

    # 4. Conectar ao PostgreSQL e salvar os vetores
    connection_string = os.getenv("DATABASE_URL")
    
    # O PGVector cria automaticamente a tabela se ela não existir
    vector_store = PGVector(
        embeddings=embeddings,
        collection_name="meus_documentos",
        connection=connection_string,
        use_jsonb=True,
    )

    # 5. Salvar no banco de dados em lotes (Batching para não estourar a cota gratuita)
    print("Gerando embeddings e salvando no banco em lotes (para respeitar a cota gratuita)...")
    
    tamanho_do_lote = 5
    total_lotes = (len(chunks) + tamanho_do_lote - 1) // tamanho_do_lote
    
    for i in range(0, len(chunks), tamanho_do_lote):
        lote = chunks[i : i + tamanho_do_lote]
        numero_do_lote = (i // tamanho_do_lote) + 1
        
        print(f"Processando lote {numero_do_lote} de {total_lotes}...")
        vector_store.add_documents(lote)
        
        # Pausa de 6 segundos para o Google não bloquear a nossa chave
        time.sleep(6) 
    
    print("Ingestão concluída com sucesso! Os dados já estão no banco vetorial.")

if __name__ == "__main__":
    main()