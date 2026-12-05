#GET simples, com verificação de status: Faça um GET em /users/3. Antes de acessar qualquer dado, confirme que status_code == 200. Imprima nome, e-mail e cidade (address["city"]) desse usuário
import requests

url = "https://jsonplaceholder.typicode.com/users/3"
resultado = requests.get(url)

if resultado.status_code == 200:
    dados =resultado.json()
    print(dados["name"], dados["email"], dados["address"]["city"])
else:
    print("não foi possível conectar")


