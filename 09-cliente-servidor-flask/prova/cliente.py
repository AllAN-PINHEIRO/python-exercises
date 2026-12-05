#Escreva um script cliente (usando requests) que testa a API do item anterior com pelo menos 3 chamadas diferentes: uma soma, uma subtração, e uma com operação inválida — imprimindo o resultado de cada uma.
import requests

url_status = "http://127.0.0.1:5000/status"
url_calculo = "http://127.0.0.1:5000/status/calculadora"

def verificar_status():
    status = requests.get(url_status)
    dado_status = status.json()
    print(dado_status, status.status_code)

def calcula_soma():
    requisicao = requests.post(url_calculo, json=({"a": 2, "b": 4, "operacao": "soma"}))
    print(requisicao.json(),requisicao.status_code)

def calcula_subtracao():
    requisicao = requests.post(url_calculo, json=({"a": 2, "b": 4, "operacao": "subtracao"}))
    print(requisicao.json())

def calcula_invalido():
    requisicao = requests.post(url_calculo, json=({"a": 2, "b": 4, "operacao": "multiplicacao"}))
    print(requisicao.json())

verificar_status()
calcula_soma()
calcula_subtracao()
calcula_invalido()