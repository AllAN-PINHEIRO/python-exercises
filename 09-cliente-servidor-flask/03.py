#Primeiro consumo de API: Use requests para fazer um GET na API pública gratuita https://jsonplaceholder.typicode.com/users (não exige nenhuma chave de acesso). Imprima o nome e o e-mail de cada usuário retornado.

import requests

resposta = requests.get("https://jsonplaceholder.typicode.com/users")

print(resposta.status_code)
dados = resposta.json()

for user in dados:
    print(user["name"], user["email"])