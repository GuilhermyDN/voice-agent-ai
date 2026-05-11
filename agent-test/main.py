import sounddevice as sd
import numpy as np
import wave
import io
from transcriber import transcrever_audio

# Parâmetros de gravação
SAMPLE_RATE = 16000  # Whisper recomenda 16kHz
CHANNELS = 1
DURATION = 5  # segundos por captura (ajuste como quiser)

def gravar_audio():
    print("Gravando áudio...")
    audio = sd.rec(int(DURATION * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=CHANNELS, dtype='int16')
    sd.wait()  # Espera terminar a gravação
    return audio

def audio_para_bytes(audio_np):
    # Converte numpy array para bytes WAV em buffer de memória
    buffer = io.BytesIO()
    with wave.open(buffer, 'wb') as wf:
        wf.setnchannels(CHANNELS)
        wf.setsampwidth(2)  # int16 = 2 bytes
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(audio_np.tobytes())
    buffer.seek(0)
    return buffer.read()

def main():
    while True:
        audio_np = gravar_audio()
        wav_bytes = audio_para_bytes(audio_np)
        texto = transcrever_audio(wav_bytes)
        print("[Transcrição]:", texto)
        print("\nPressione Ctrl+C para sair ou espere para gravar novamente.\n")

if __name__ == "__main__":
    main()
