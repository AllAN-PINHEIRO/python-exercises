from flask import Flask, jsonify, request

app = Flask(__name__)
tarefas = []

@app.route("/tarefas", methods=["POST"])
def criar_tarefa():
    dados = request.get_json()
    dados.raise_for_status()
    try:
        nova_tarefa = {
            "id": len(tarefas) + 1,
            "descricao": dados,
            "concluida": False
        }
        tarefas.append(nova_tarefa)
    except :
        print("dados faltantes")

        
    return jsonify(nova_tarefa), 201