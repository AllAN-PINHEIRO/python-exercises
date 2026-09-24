#GET numa lista, filtrando com o que você já sabe: Faça um GET em /posts (retorna 100 posts). Sem usar nada novo deste módulo, use um for normal para contar quantos posts têm userId igual a 1.
import requests
resposta_url = requests.get("https://jsonplaceholder.typicode.com/posts")
dados = resposta_url.json()

total = 0
for posts in dados:
    if posts["userId"] == 1:
        total += 1
print(total)
