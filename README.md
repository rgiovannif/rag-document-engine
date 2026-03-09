# Motor de Busca Semântica em PDF (RAG)

Este projeto é uma aplicação de linha de comando (CLI) que implementa a arquitetura RAG (Retrieval-Augmented Generation). Ele é capaz de ler um arquivo PDF, armazenar suas informações em um banco de dados vetorial e responder a perguntas com base estritamente no conteúdo do documento.

## 🚀 Tecnologias Utilizadas
- **Linguagem:** Python 3
- **Framework:** LangChain
- **Banco de Dados:** PostgreSQL com extensão pgVector (via Docker)
- **IA e Embeddings:** Google Gemini (`gemini-2.5-flash` e `gemini-embedding-001`)

---

## 📋 Pré-requisitos

Antes de começar, certifique-se de ter instalado em sua máquina:
- [Python](https://www.python.org/downloads/) (Recomendado 3.9 ou superior)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (Rodando em background)
- Uma chave de API do Google Gemini ([Google AI Studio](https://aistudio.google.com/))

---

## 🛠️ Configuração do Ambiente

**1. Clone o repositório e acesse a pasta:**
```bash
git clone [https://github.com/SEU_USUARIO/rag-document-engine.git](https://github.com/SEU_USUARIO/rag-document-engine.git)
cd rag-document-engine
```

**2. Crie e ative o ambiente virtual:**

No Windows:
```bash
python -m venv venv
.\venv\Scripts\activate
```

No Linux/Mac:
```bash
python3 -m venv venv
source venv/bin/activate
```

**3. Instale as dependências:**
```bash
pip install -r requirements.txt
```

**4. Configure as Variáveis de Ambiente:**
Crie um arquivo `.env` na raiz do projeto e adicione as seguintes chaves:
```env
GOOGLE_API_KEY=sua_chave_de_api_do_gemini_aqui
DATABASE_URL=postgresql+psycopg://admin:adminpassword@localhost:5432/vetores_db
```

**5. Adicione o PDF:**
Certifique-se de colocar o arquivo que deseja analisar na raiz do projeto com o nome exato de `document.pdf`.

> **⚠️ OBSERVAÇÃO IMPORTANTE:** Para o escopo da avaliação deste desafio, o sistema foi estruturado e testado utilizando o **mesmo PDF de exemplo** fornecido nas aulas. Para que a validação do contexto e das respostas funcione conforme o esperado no terminal, é estritamente recomendado utilizar este mesmo arquivo durante o teste.

---

## ⚙️ Ordem de Execução

Siga rigorosamente a ordem abaixo para executar a aplicação:

**Passo 1: Subir o banco de dados**
Inicie o contêiner do PostgreSQL com pgVector em segundo plano:
```bash
docker compose up -d
```

**Passo 2: Executar a ingestão do PDF**
Leia o PDF, gere os embeddings matemáticos e salve-os no banco de dados (o processo processa os dados em lotes para respeitar os limites de requisição da API gratuita):
```bash
python src/ingest.py
```

**Passo 3: Rodar o Chat**
Inicie a interface de linha de comando para fazer perguntas sobre o documento:
```bash
python src/chat.py
```

Para encerrar o chat a qualquer momento, digite `sair`.

---

## 🧹 Limpeza (Opcional)
Quando terminar de usar, você pode desligar e apagar o banco de dados rodando:
```bash
docker compose down -v
```