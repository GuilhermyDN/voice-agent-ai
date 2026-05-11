from openai import OpenAI
import config

client = OpenAI(api_key=config.OPENAI_API_KEY)

def enviar_para_gpt(texto, user):
    try:
        resposta = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": f"Você é um assistente em reuniões ajudando o usuário {user['nome']} a entender os assuntos discutidos."},
                {"role": "user", "content": texto}
            ]
        )
        return resposta.choices[0].message.content.strip()
    except Exception as e:
        print("[Erro GPT]:", e)
        return ""
