import tkinter as tk
from tkinter import messagebox
import sounddevice as sd
import numpy as np
import queue
import threading
from transcriber import transcrever_bloco
from chatbot import enviar_para_gpt

# Fila de áudio
q = queue.Queue()

# ESCOLHA O DISPOSITIVO DE ENTRADA (VB-CABLE)
DEVICE_INDEX = 3  # <-- Mude para o índice correto do seu VB-Audio Cable

def callback(indata, frames, time, status):
    if status:
        print(status)
    q.put(indata.copy())

def processar_audio(user):
    buffer = []
    while True:
        bloco = q.get()
        buffer.append(bloco)

        if len(buffer) >= 5:
            audio_chunk = np.concatenate(buffer)
            buffer.clear()

            texto = transcrever_bloco(audio_chunk)
            print("[Você disse]:", texto)

            if texto.strip():
                resposta = enviar_para_gpt(texto, user)
                print("[🤖 Resposta]:", resposta)

def iniciar_escuta(user):
    threading.Thread(target=processar_audio, args=(user,), daemon=True).start()
    try:
        with sd.InputStream(device=DEVICE_INDEX, callback=callback, channels=1, samplerate=16000):
            print("🎧 Escutando... Pressione o botão para parar.")
            input("Pressione ENTER para parar...\n")
    except Exception as e:
        print("Erro ao iniciar escuta:", e)

# INTERFACE TKINTER
def iniciar_interface():
    def ao_clicar():
        nome = entrada_nome.get().strip()
        if not nome:
            messagebox.showerror("Erro", "Digite seu nome")
            return
        botao_iniciar.config(state=tk.DISABLED)
        threading.Thread(target=iniciar_escuta, args=({"nome": nome},), daemon=True).start()

    janela = tk.Tk()
    janela.title("Assistente IA Reunião")
    janela.geometry("300x150")

    tk.Label(janela, text="Seu nome:").pack(pady=5)
    entrada_nome = tk.Entry(janela)
    entrada_nome.pack(pady=5)

    botao_iniciar = tk.Button(janela, text="Iniciar Captura de Áudio", command=ao_clicar)
    botao_iniciar.pack(pady=10)

    janela.mainloop()

if __name__ == "__main__":
    iniciar_interface()
