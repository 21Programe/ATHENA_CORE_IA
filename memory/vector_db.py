import chromadb
from langchain_ollama import OllamaEmbeddings

# Configura o banco de dados para salvar os dados em uma pasta local
def inicializar_banco_vetorial():
    # Cria a persistência física no disco
    client = chromadb.PersistentClient(path="./athena_memory_storage")
    embeddings = OllamaEmbeddings(model="mxbai-embed-large")
    
    # Cria ou carrega a coleção de memórias [1]
    collection = client.get_or_create_collection(name="athena_long_term_memory")
    print("Athena: Banco de memória persistente inicializado.")
    return collection