#Com a API do exercício 4 rodando, escreva um script Python separado que usa requests para: 
#listar as tarefas, criar uma nova, e listar de novo para confirmar que apareceu. Isso simula exatamente como um frontend (ou outro sistema) consumiria seu backend.
import requests

class COnsumindoAPI:
    url_listar = requests.get("http://127.0.0.1:5000/tarefas")
    url_adicionar_tarefa = "http://127.0.0.1:5000/inserir_tarefa"

    def listar_tarefas(url_listar):
        if url_listar.status_code == 200:

            resposta = url_listar.json()
            print(resposta)
        else:
            print("erro ao tentar listar as tarefas")


    def adicionar_tarefas(url_adicionar_tarefa):
        nova_tarefa = "tcc"
        url_adicionar_tarefa = requests.post(url_adicionar_tarefa, json=nova_tarefa)

    #adicionar_tarefas(url_adicionar_tarefa)
    listar_tarefas(url_listar)