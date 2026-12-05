#Tratando as duas categorias de erro separadamente: Escreva uma função buscar_usuario(id_usuario) que faz GET em /users/{id_usuario}, usando raise_for_status(). 
# Capture separadamente: Timeout, ConnectionError, e HTTPError, com uma mensagem diferente para cada. Teste com um id_usuario que não existe (ex: 9999) para forçar o HTTPError.

import requests

def buscar_usuario(id_usuario):
    try:
        resposta = requests.get(f"https://jsonplaceholder.typicode.com/users/{id_usuario}", timeout=5)
        resposta.raise_for_status()
        dados = resposta.json()
        return dados
    except requests.exceptions.HTTPError as erro:
       #poderia vim uma mensagem personalizada aqui mas como meio de boa pratico estou retornando o erro como
       #print(f"erro ao capturar os dados, {erro}") os outro sqguem o mesmo formato
       return erro
    except requests.exceptions.ConnectionError as erro:
         return erro
    except requests.exceptions.Timeout as erro:
        return erro

    
print(buscar_usuario(999))