import os
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv("API_URL", "http://localhost/agent/api.php")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
DURACAO_AUDIO = int(os.getenv("DURACAO_AUDIO", "30"))
