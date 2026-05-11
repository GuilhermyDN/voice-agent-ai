import sounddevice as sd
import numpy as np
import openai
import queue
import threading
import soundfile as sf
import tempfile
from openai import OpenAI
import config

client = OpenAI(api_key=config.OPENAI_API_KEY)
q = queue.Queue()

# 🎧 Callback para capturar som do sistema via VB-Audio
def callback(indata, frames, time, status):
    q.put(indata.copy())

# 🎤 Transcrição usando OpenAI Whisper
def transcrever_bloco(audio_chunk):
    try:
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=True) as tmpfile:
            sf.write(tmpfile, audio_chunk, 16000, format='WAV')
            tmpfile.flush()
            tmpfile.seek(0)
            with open(tmpfile.name, "rb") as f:
                response = client.audio.transcriptions.create(
                    model="whisper-1",
                    file=f
                )

            return response.text
    except Exception as e:
        return f"[Erro ao transcrever]: {e}"

# 🤖 Envio para GPT
def enviar_para_gpt(mensagem, user):
    try:
        completion = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": f"Você é um assistente pessoal do usuário {user}."},
                {"role": "user", "content": mensagem}
            ]
        )
        return completion.choices[0].message.content
    except Exception as e:
        return f"[Erro GPT]: {e}"

# 🔁 Processamento contínuo
def processar_audio_em_tempo_real(user):
    buffer = []
    while True:
        bloco = q.get()
        buffer.append(bloco)

        if len(buffer) >= 5:
            audio_chunk = np.concatenate(buffer)
            buffer.clear()

            if np.max(audio_chunk) < 0.01:
                continue  # ignora silêncio

            texto = transcrever_bloco(audio_chunk)
            print("📝 Você disse:", texto)

            if texto.strip():
                resposta = enviar_para_gpt(texto, user)
                print("🤖 IA:", resposta)

# ▶️ Inicia captura do som do sistema (VB-Audio)
def iniciar_escuta(user):
    print("🎧 Escutando o áudio do sistema via VB-Cable...")
    threading.Thread(target=processar_audio_em_tempo_real, args=(user,), daemon=True).start()

    # 🔍 lista os dispositivos e tenta encontrar VB-Audio
    device_name = "CABLE Output"
    device_id = None
    for i, dev in enumerate(sd.query_devices()):
        if device_name.lower() in dev['name'].lower() and dev['max_input_channels'] > 0:
            device_id = i
            break

    if device_id is None:
        raise RuntimeError("⚠️ Dispositivo VB-Audio Cable (CABLE Output) não encontrado!")

    with sd.InputStream(callback=callback, channels=1, samplerate=16000, device=device_id):
        input("✅ Pressione ENTER para parar...\n")
