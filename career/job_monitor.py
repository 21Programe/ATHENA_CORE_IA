from jobspy import scrape_jobs
import pandas as pd

def buscar_oportunidades_ti(termo_busca="Desenvolvedor Python", localizacao="Brasil", limite=15):
    """
    Busca vagas em múltiplas plataformas para o perfil do usuário.
    O JobSpy lida internamente com a evasão de anti-bots. 
    """
    try:
        vagas = scrape_jobs(
            site_name=["linkedin", "indeed", "glassdoor"],
            search_term=termo_busca,
            location=localizacao,
            results_wanted=limite,
            country_alike="BR"
        )
        
        # Filtra e retorna as colunas mais relevantes
        vagas_filtradas = vagas[['title', 'company', 'job_url', 'description']]
        return vagas_filtradas.to_dict('records')
    
    except Exception as e:
        return f"Erro ao buscar vagas: {str(e)}"