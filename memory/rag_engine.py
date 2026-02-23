import os
from langchain_core.tools import tool

ARQUIVO_MEMORIA = "./athena_memoria.txt"

@tool
def salvar_memoria(texto: str) -> str:
    """Usa esta ferramenta para salvar informações importantes sobre o usuário, senhas, ou contexto do projeto."""
    # Escreve a nova memória no final do arquivo de texto
    with open(ARQUIVO_MEMORIA, "a", encoding="utf-8") as f:
        f.write(f"- {texto}\n")
    return "Informação salva na memória da Athena com sucesso!"

@tool
def buscar_memoria(pergunta: str) -> str:
    """Usa esta ferramenta para buscar informações antigas na sua memória quando não souber a resposta."""
    if not os.path.exists(ARQUIVO_MEMORIA):
        return "Nenhuma informação encontrada na memória."
    
    # Lê todas as memórias salvas
    with open(ARQUIVO_MEMORIA, "r", encoding="utf-8") as f:
        memorias = f.read()
        
    return f"Aqui estão as suas memórias salvas. Use-as para responder à pergunta: \n{memorias}"