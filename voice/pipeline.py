from faster_whisper import WhisperModel
import os

# Usando o modelo 'tiny' que é o mais rápido de todos
model_path = "tiny" 
stt_model = WhisperModel(model_path, device="cpu", compute_type="int8")

def escutar_usuario(caminho_audio):
    if not os.path.exists(caminho_audio):
        return ""
    
    # Transcreve o áudio
    segments, info = stt_model.transcribe(caminho_audio, beam_size=1)
    texto = " ".join([segment.text for segment in segments])
    return texto.strip()
        
    print("🎙️ Transcrevendo áudio...")
    segments, info = stt_model.transcribe(caminho_audio, beam_size=1)
    
    texto_transcrito = " ".join([segment.text for segment in segments])
    return texto_transcrito.strip()

# Abaixo, deixei preparado o código do Piper (para ela falar) que você pediu no começo.
def falar(texto, arquivo_saida="resposta.wav"):
    """Transforma o texto da Athena em voz."""
    # NOTA: O piper precisa estar instalado no seu Windows para isso funcionar!
    comando = f'echo "{texto}" | piper --model en_US-lessac-medium.onnx --output_file {arquivo_saida}'
    os.system(comando)

# Área de teste isolado
if __name__ == "__main__":
    print("✅ Módulo de voz está rodando perfeitamente!")
    print("Para testar de verdade, coloque um arquivo 'teste.wav' nesta pasta e descomente as linhas abaixo.")
    # texto = escutar_usuario("teste.wav")
    # print(f"Você disse: {texto}")