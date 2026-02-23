from core.agent import llm

def gerar_codigo_melhorado(codigo_atual: str, estrutura_ast: list, instrucao_usuario: str) -> str:
    """
    Pede para o LLM gerar uma versão melhorada do código baseado na arquitetura (AST).
    """
    contexto_arquitetura = "\n".join(estrutura_ast)
    
    prompt = (
        "Você é o módulo de auto-evolução da ATHENA. "
        "Aqui está a arquitetura atual extraída via AST:\n"
        f"{contexto_arquitetura}\n\n"
        "Aqui está o código bruto:\n"
        f"{codigo_atual}\n\n"
        f"INSTRUÇÃO DO USUÁRIO: {instrucao_usuario}\n\n"
        "Reescreva o código aplicando a melhoria. Retorne APENAS o código Python válido, sem explicações extras."
    )
    
    resposta = llm.invoke(prompt)
    
    # Limpa as tags de markdown do código gerado pelo LLM
    codigo_limpo = resposta.content.replace("```python", "").replace("```", "").strip()
    return codigo_limpo

# O fluxo futuro será: ler arquivo (Passo 11) -> gerar_codigo_melhorado (Passo 16) -> testar no Docker (Passo 5)