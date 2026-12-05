#POST simples: Envie um novo post para /posts, com {"title": "meu post", "body": "conteudo", "userId": 1}. Imprima o status_code e o corpo da resposta. 
# (Essa API de teste não salva de verdade, mas simula a resposta como se tivesse salvo, geralmente devolvendo id: 101.)

import requests
url = "https://jsonplaceholder.typicode.com/posts"

novo_post = {
    "userId": 1,
    "title": "meu post",
    "body":"conteudo",
}

resposta = requests.post(url, json=novo_post)
print(resposta.status_code)
print(resposta.json())