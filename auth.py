from api import login

def autenticar():
    email = input("Email: ").strip()
    senha = input("Senha: ").strip()
    resultado = login(email, senha)

    if resultado["status"] != "ok":
        print("Erro:", resultado["mensagem"])
        return None
    return resultado["user"]
