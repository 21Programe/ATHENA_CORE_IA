from langchain_ollama import ChatOllama
import os

def carregar_diretrizes():
    caminho = os.path.join("core", "prompt_master.txt")
    with open(caminho, "r", encoding="utf-8") as f:
        return f.read()

def inicializar_llm(modelo="qwen2.5-coder:7b"):
    """
    Inicializa o motor de inferência local. 
    Aviso: Para Python 3.14, ignore os alertas de Pydantic V1 se o sistema iniciar .
    """
    return ChatOllama(
        model=modelo,
        temperature=0.1,
        num_ctx=8000 # Janela de contexto para análise de arquivos [1]
    )

llm_padrao = inicializar_llm()
diretrizes = carregar_diretrizes()