import io
from openai import OpenAI
import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)  # Certifique-se que OPENAI_API_KEY está configurada no ambiente

def transcrever_audio(wav_bytes: bytes) -> str:
    # Aqui enviamos o áudio direto via bytes para o Whisper
    audio_file = io.BytesIO(wav_bytes)
    
    # Importante: o método 'client.audio.transcriptions.create' espera um arquivo (file) do tipo IOBase
    response = client.audio.transcriptions.create(
        file=audio_file,
        model="whisper-1",
        response_format="text",
        language="pt"  # ou outro idioma que quiser
    )
    return response
