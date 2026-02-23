from langchain_ollama import ChatOllama
from langgraph.prebuilt import create_react_agent
from langchain_core.tools import tool

# Importando as ferramentas de memória que acabamos de criar!
from memory.rag_engine import salvar_memoria, buscar_memoria

@tool
def ler_arquivo(caminho: str) -> str:
    """Lê o conteúdo de um arquivo local."""
    try:
        with open(caminho, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"Erro ao ler arquivo: {e}"

# Mantemos o modelo 7b que funcionou bem na sua máquina
llm = ChatOllama(model="qwen2.5-coder:7b", temperature=0.1)

# Entregamos as novas ferramentas na mão da IA
tools = [ler_arquivo, salvar_memoria, buscar_memoria]

# Atualizamos as instruções para ela usar a memória
prompt_sistema = """Você é a ATHENA CORE AI, uma assistente proativa de engenharia de software e cibersegurança. 
Sempre que o usuário te contar um detalhe importante, use a ferramenta 'salvar_memoria'.
Sempre que você não souber algo sobre o usuário ou o projeto, use a ferramenta 'buscar_memoria'.
Responda sempre em português do Brasil de forma clara e objetiva."""

agent_executor = create_react_agent(llm, tools, prompt=prompt_sistema)