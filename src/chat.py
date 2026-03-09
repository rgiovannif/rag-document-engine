import os
from dotenv import load_dotenv
from search import buscar_documentos
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

load_dotenv()

def main():
    print("==================================================")
    print(" Assistente RAG de Documentos (Digite 'sair' para encerrar)")
    print("==================================================\n")
    
    # Configura a LLM do Gemini. 
    # Nota: Usamos gemini-2.5-flash pois é a nomenclatura padrão da API atual.
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
    
    # O Prompt obrigatório do desafio
    template_prompt = """CONTEXTO:
{contexto}

REGRAS:
- Responda somente com base no CONTEXTO.
- Se a informação não estiver explicitamente no CONTEXTO, responda:
  "Não tenho informações necessárias para responder sua pergunta."
- Nunca invente ou use conhecimento externo.
- Nunca produza opiniões ou interpretações além do que está escrito.

EXEMPLOS DE PERGUNTAS FORA DO CONTEXTO:
Pergunta: "Qual é a capital da França?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Quantos clientes temos em 2024?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Você acha isso bom ou ruim?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

PERGUNTA DO USUÁRIO:
{pergunta}

RESPONDA A "PERGUNTA DO USUÁRIO"
"""
    prompt = PromptTemplate(template=template_prompt, input_variables=["contexto", "pergunta"])
    
    # Loop do Chat no Terminal
    while True:
        pergunta_usuario = input("PERGUNTA: ")
        
        # Condição de saída
        if pergunta_usuario.lower() in ['sair', 'exit', 'quit']:
            print("Encerrando o chat...")
            break
            
        # 1. Busca no banco de dados
        resultados_busca = buscar_documentos(pergunta_usuario, k=10)
        
        # 2. Concatena os textos encontrados
        textos_contexto = []
        for doc, score in resultados_busca:
            textos_contexto.append(doc.page_content)
            
        contexto_concatenado = "\n\n---\n\n".join(textos_contexto)
        
        # 3. Formata o prompt com os dados reais
        prompt_formatado = prompt.format(contexto=contexto_concatenado, pergunta=pergunta_usuario)
        
        # 4. Chama a LLM e exibe a resposta
        try:
            resposta = llm.invoke(prompt_formatado)
            print(f"RESPOSTA: {resposta.content}\n")
        except Exception as e:
            print(f"\n[Erro] Falha ao consultar o Gemini: {e}\n")

if __name__ == "__main__":
    main()