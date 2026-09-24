#"quando eu abro o sistema pela primeira vez, sem nenhuma tarefa salva ainda, ele quebra com um erro."
import json

def carregar_tarefas():
    try:
        with open("tarefas.json", "r") as arquivo:
            dados = json.load(arquivo)
            return dados
    except FileNotFoundError:
        with open ("tarefas.json", "w") as arquivo:
            json.dump([],arquivo)
        return []


def adicionar_tarefa(descricao):
    tarefas = carregar_tarefas()
    tarefas.append(descricao)
    try:
        with open("tarefas.json", "w") as arquivo:
            json.dump(tarefas, arquivo)
    except ValueError:
        return f"ocorreu um erro"

adicionar_tarefa("Estudar Python")



#"erro" identificados, os arquivos estavão sendo abertos mais não estavam sendo fechados
# outra coisa é que ele estava tentando adicionar um em um arquivo que não existia ou não criava antes, 
#alterações, adicionei o with open para que p arquivo seja fechado automaticamente, adicionei algumas execções de erro também para caso o arquivo não exista ele seja criado e retorne uma lista vazia inicalmente assim o sistema não quebra e salva a solicitação do usuario
