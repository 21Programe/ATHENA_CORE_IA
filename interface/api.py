from fastapi import FastAPI, UploadFile, File
from fastapi.responses import StreamingResponse
import asyncio
import os
import shutil
import tempfile

# Importando seus módulos
from core.agent import agent_executor 
from voice.pipeline import escutar_usuario

app = FastAPI()

async def gerador_resposta_llm(pergunta: str):
    """Gera a resposta da IA palavra por palavra."""
    yield "Athena: ".encode('utf-8')
    try:
        # Chama o agente LangGraph que configuramos
        estado_final = agent_executor.invoke({"messages": [("user", pergunta)]})
        resposta = estado_final["messages"][-1].content
        
        for palavra in resposta.split(" "):
            yield (palavra + " ").encode('utf-8')
            await asyncio.sleep(0.05)
    except Exception as e:
        yield f"\n[Erro no processamento da IA: {e}]".encode('utf-8')

@app.get("/chat")
async def chat_stream(pergunta: str):
    """Rota para mensagens de texto."""
    return StreamingResponse(gerador_resposta_llm(pergunta), media_type="text/plain")

@app.post("/chat_audio")
async def chat_audio_stream(audio: UploadFile = File(...)):
    """Rota para mensagens de voz."""
    temp_dir = tempfile.gettempdir()
    caminho_audio = os.path.join(temp_dir, "athena_voz_temp.wav")
    
    try:
        # 1. Salva o áudio
        with open(caminho_audio, "wb") as buffer:
            shutil.copyfileobj(audio.file, buffer)
        
        # 2. Transcreve
        texto_transcrito = escutar_usuario(caminho_audio)
        print(f"DEBUG - Transcrição: {texto_transcrito}")
        
        # --- AQUI ESTAVA O ERRO, AGORA CORRIGIDO ---
        if not texto_transcrito or len(texto_transcrito) < 2:
            yield "Athena: Não consegui ouvir nada. Pode repetir?".encode('utf-8')
            return # Aqui o return vazio é permitido para encerrar a função

        # 3. Retorna o texto e a resposta da IA
        yield f"[Você disse: {texto_transcrito}]\n\n".encode('utf-8')
        
        async for chunk in gerador_resposta_llm(texto_transcrito):
            yield chunk

    except Exception as e:
        print(f"ERRO CRÍTICO: {e}")
        yield f"Erro no servidor: {e}".encode('utf-8')
    finally:
        if os.path.exists(caminho_audio):
            os.remove(caminho_audio)