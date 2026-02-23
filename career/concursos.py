import requests
from bs4 import BeautifulSoup

def buscar_concursos_ti(estado="SP"):
    """
    Extrai editais de TI ativos usando BeautifulSoup do PCI Concursos.
    """
    url = f"https://www.pciconcursos.com.br/concursos/{estado.lower()}/"
    headers = {"User-Agent": "Mozilla/5.0"} # Header para evitar bloqueio de bot

    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # CORREÇÃO DO ERRO 1: Inicializando a lista vazia
        concursos = []

        # CORREÇÃO DO ERRO 2: Definindo a lista de filtros técnicos
        palavras_tecnicas = ["TI", "INFORMÁTICA", "SISTEMAS", "ANALISTA", "DESENVOLVEDOR", "COMPUTAÇÃO"]

        # Busca por blocos de concursos (classe 'ca' no PCI Concursos)
        for item in soup.find_all('div', class_='ca'):
            link_tag = item.find('a')
            if link_tag:
                titulo = link_tag.text
                # Verifica se o título contém alguma das palavras da nossa lista
                if any(p in titulo.upper() for p in palavras_tecnicas):
                    concursos.append({
                        "vaga": titulo, 
                        "link": link_tag['href']
                    })
        return concursos
    except Exception as e:
        return f"Erro na busca: {str(e)}"