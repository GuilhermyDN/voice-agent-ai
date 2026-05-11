import sounddevice as sd
import scipy.io.wavfile as wav
import tempfile
from config import DURACAO_AUDIO

def gravar_audio():
    fs = 44100
    print("🎙️ Gravando...")
    audio = sd.rec(int(DURACAO_AUDIO * fs), samplerate=fs, channels=1)
    sd.wait()

    caminho = tempfile.mktemp(suffix=".wav")
    wav.write(caminho, fs, audio)
    print("📁 Áudio salvo em:", caminho)
    return caminho
