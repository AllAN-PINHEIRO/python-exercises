import requests

url = "http://127.0.0.1:5000/recado"

def lista_de_recados():
    dados_url = requests.get(url)
    dados = dados_url.json()
    print(dados)

def criando_recado():
    recado = {"texto": "tomar banho"}
    resultado = requests.post(url, json=recado)
    print(resultado, resultado.status_code)

def remover_recado(indice):
    resultado = requests.delete(f"http://127.0.0.1:5000/recado/{indice}")
    print(resultado, resultado.status_code)

criando_recado()
lista_de_recados()
remover_recado(1)
lista_de_recados()
remover_recado(4)
