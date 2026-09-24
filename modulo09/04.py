#CRUD completo com Flask: Crie uma API para gerenciar uma lista de tarefas (pode reaproveitar a lógica do Módulo 6), 
# com endpoints: GET /tarefas (lista todas), POST /tarefas (cria uma nova), DELETE /tarefas/<id> (remove uma). Pode usar uma lista em memória por enquanto (sem banco).
import sys
import os
from flask import Flask, jsonify, request
caminho_pai = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(caminho_pai)
from blocoF.ListaTarefas import Tarefas
import sqlite3
app = Flask(__name__)


class API:

    def __init__(self):
        self.tarefas = Tarefas()
        
    def listar_tarefas_banco(self):
        conexao = sqlite3.connect("banco_tarefas.db")
        cursor = conexao.cursor()
        
        
        cursor.execute("SELECT * FROM tarefas")
        resultado = cursor.fetchall()
        conexao.close()
        return resultado

    def adicionar_tarefas_banco(self,tarefa):
        conexao = sqlite3.connect("banco_tarefas.db")
        cursor = conexao.cursor()
        cursor.execute("INSERT INTO tarefas (descricao) VALUES (?)", (tarefa,))
        conexao.commit()
        conexao.close()


gerenciadoAPI = API()

@app.route("/tarefas", methods=["GET"])
def lista_tarefas():
    #utilizava o arquivo de tarefas para acessa e salvar em json, aqui bastaria devolver
    #tarefas = gerenciadoAPI.tarefas.listar_tarefas()
    lista_tarefas_do_banco = gerenciadoAPI.listar_tarefas_banco()
    return jsonify(lista_tarefas_do_banco)

@app.route("/inserir_tarefa", methods=["POST"])
def inserir_tarefa():
    nova_tarefa = request.get_json()
    #gerenciadoAPI.tarefas.adicionar_tarefa(nova_tarefa)
    gerenciadoAPI.adicionar_tarefas_banco(nova_tarefa)
    return jsonify({"mensagem": "Tarefa inserida com sucesso!"}), 201
    


if __name__ == "__main__":
    app.run(debug=True)