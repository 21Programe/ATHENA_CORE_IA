import re

def analisar_email_phishing(texto_email: str) -> list:
    """
    Avalia um texto buscando indicadores comuns de phishing educacionalmente.
    """
    # CORREÇÃO: Adicionado [] para inicializar a lista de alertas
    alertas = []

    # Procura por URLs no texto através de expressões regulares
    urls = re.findall(r'(https?://[^\s]+)', texto_email)
    if urls:
        alertas.append(f"Atenção: URLs detectadas ({len(urls)}). Verifique se o domínio é legítimo.")

    # Busca por palavras-chave que induzem urgência ou pânico
    palavras_suspeitas = ["urgente", "senha", "conta suspensa", "clique aqui", "imediato"]
    
    for palavra in palavras_suspeitas:
        if palavra in texto_email.lower():
            alertas.append(f"Gatilho de engenharia social detectado: '{palavra}'.")

    if not alertas:
        alertas.append("Nenhum indicador óbvio de phishing encontrado na análise estática.")
        
    return alertas

# Exemplo de teste:
email_teste = "URGENTE: Sua conta suspensa! Clique aqui: http://site-falso.com para trocar sua senha."
print(analisar_email_phishing(email_teste))