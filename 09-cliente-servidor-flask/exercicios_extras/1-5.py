#Função reutilizável (sem classe, sem Flask): Escreva uma função listar_todos_os_comentarios_de_um_post(post_id) que faz GET em /posts/{post_id}/comments e retorna (com return, não print) só uma lista com os e-mails de quem comentou. 
# Chame a função para 2 posts diferentes e imprima o resultado de cada chamada separadamente, fora da função.
import requests

def listar_todos_os_comentarios_de_um_post(post_id):
    requisicao = requests.get(f"https://jsonplaceholder.typicode.com/posts/{post_id}/comments")
    dados = requisicao.json()
    lista_email = []
    for comentario in dados:
        lista_email.append(comentario["email"])
    return lista_email
   
        

print(listar_todos_os_comentarios_de_um_post(1))