import docker
import os

client = docker.from_env()

def executar_testes_na_sandbox():
    """
    Sobe um container efêmero para validar scripts na pasta /sandbox.[2]
    """
    caminho_sandbox = os.path.abspath("sandbox")
    caminho_tests = os.path.abspath("tests")
    
    try:
        # Executa o container isolado montando as pastas como volumes de leitura [3, 4]
        container = client.containers.run(
            image="python:3.10-slim",
            command="bash -c 'pip install pytest && pytest /app/tests'",
            volumes={
                caminho_sandbox: {'bind': '/app/sandbox', 'mode': 'ro'},
                caminho_tests: {'bind': '/app/tests', 'mode': 'ro'}
            },
            remove=True,
            stdout=True,
            stderr=True
        )
        return True, container.decode('utf-8')
    except docker.errors.ContainerError as e:
        # Captura o erro exato para a IA tentar corrigir no próximo ciclo [5, 6]
        return False, e.stderr.decode('utf-8')