import nmap

def scan_educacional_portas(alvo: str = "127.0.0.1"):
    """
    Módulo educativo de segurança.
    A IA usa isso para demonstrar como um mapeamento de rede funciona.
    """
    try:
        nm = nmap.PortScanner()
        # Escaneia as portas mais comuns de forma rápida (FTP, SSH, HTTP, HTTPS)
        nm.scan(alvo, '21-443')
        
        # O ERRO ESTAVA AQUI: Adicionado os colchetes []
        resultados = [] 
        
        for host in nm.all_hosts():
            for proto in nm[host].all_protocols():
                # Obtém as portas encontradas
                portas = sorted(nm[host][proto].keys())
                for porta in portas:
                    estado = nm[host][proto][porta]['state']
                    resultados.append(f"Porta: {porta} | Estado: {estado}")
                    
        return resultados
    except Exception as e:
        return [f"Erro ao escanear: {e}"]

# Exemplo de como rodar o código:
if __name__ == "__main__":
    lista_portas = scan_educacional_portas("127.0.0.1")
    for item in lista_portas:
        print(item)