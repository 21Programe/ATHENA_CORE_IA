# Importa o modelo LLM que configuramos no Passo 2
from core.agent import llm 

def gerar_reflexao_diaria(logs_do_dia: list):
    """
    Analisa os eventos do dia e gera uma reflexão para o usuário.
    """
    contexto = "\n".join(logs_do_dia)
    
    prompt = (
        "Você é a ATHENA, minha mentora de autoconhecimento. "
        "Aqui está o registro do meu trabalho e interações de hoje:\n"
        f"{contexto}\n\n"
        "Com base nisso, faça uma reflexão profunda. Aponte padrões positivos, "
        "identifique onde eu perdi foco (se houver), e me dê uma orientação estoica "
        "e motivacional para amanhã."
    )
    
    # Chama o Ollama localmente para gerar a resposta
    resposta = llm.invoke(prompt)
    return resposta.content