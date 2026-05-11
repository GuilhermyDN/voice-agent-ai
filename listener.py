import sounddevice as sd
import numpy as np
import openai
import queue
import threading
from transcriber import transcrever_bloco
from chatbot import enviar_para_gpt

q = queue.Queue()

def callback(indata, frames, time, status):
    q.put(indata.copy())

def processar_audio_em_tempo_real(user):
    buffer = []

    while True:
        bloco = q.get()
        buffer.append(bloco)

        if len(buffer) >= 5:  # ~2 segundos (ajuste como quiser)
            audio_chunk = np.concatenate(buffer)
            buffer.clear()

            texto = transcrever_bloco(audio_chunk)
            print("[Você disse]:", texto)

            if texto.strip():
                resposta = enviar_para_gpt(texto, user)
                print("[IA]:", resposta)

def iniciar_escuta(user):
    threading.Thread(target=processar_audio_em_tempo_real, args=(user,), daemon=True).start()
    with sd.InputStream(callback=callback, channels=1, samplerate=16000):
        print("[Escutando...] (pressione ENTER para parar)")
        input()
