import ast

def extrair_arquitetura_codigo(caminho_arquivo: str):
    """
    Lê o código e extrai a estrutura (classes e funções) para dar contexto à IA.
    """
    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as f:
            codigo = f.read()
            
        arvore = ast.parse(codigo)
        # CORREÇÃO: Inicializando a lista para evitar o erro de expressão esperada
        estrutura = []
        
        for no in ast.walk(arvore):
            if isinstance(no, ast.FunctionDef):
                estrutura.append(f"Função encontrada: {no.name}")
            elif isinstance(no, ast.ClassDef):
                estrutura.append(f"Classe encontrada: {no.name}")
                
        return estrutura
    except Exception as e:
        return [f"Erro ao analisar código: {str(e)}"] # Retornando lista para manter consistência