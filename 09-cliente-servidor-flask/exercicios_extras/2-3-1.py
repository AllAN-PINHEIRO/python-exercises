import requests

url = "http://127.0.0.1:5000/cadastro"

cadastro = {
    "nome": "Allan",
    "idade": 23
}

resposta = requests.post(url, json=cadastro)
print("Teste Sucesso:", resposta.status_code, resposta)