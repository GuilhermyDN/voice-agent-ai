import requests
from config import API_URL

def login(email, senha):
    response = requests.post(API_URL + "?rota=login", data={
        "email": email,
        "password": senha
    })
    return response.json()

def checar_minutos(user_id):
    response = requests.post(API_URL + "?rota=minutos", data={
        "user_id": user_id
    })
    return response.json()

def atualizar_minutos(user_id, minutos_usados):
    response = requests.post(API_URL + "?rota=atualizarMinutos", data={
        "user_id": user_id,
        "minutos_usados": minutos_usados
    })
    return response.json()
