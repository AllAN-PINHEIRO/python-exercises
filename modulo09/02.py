#Tratando erro de requisição: Tente fazer um GET numa URL que não existe (ex: https://jsonplaceholder.typicode.com/isso-nao-existe) 
# e trate o caso usando try/except/raise_for_status(), mostrando uma mensagem amigável em vez de deixar o programa quebrar.

import requests


try:
    resposta = requests.get("https://jsonplaceholder.typicode.com/isso-nao-existe", timeout=5)
    resposta.raise_for_status()
    dados = resposta.json()
except requests.exceptions.Timeout:
    print("API demorou a responder")
except requests.exceptions.ConnectionError:
    print("não foi possivel conectar a API")
except requests.exceptions.HTTPError as erro:
    print(f" API retornou um erro: {erro}")
