from flask import Flask, jsonify, request
import sqlite3

app = Flask(__name__)

def conectar():
    conexao = sqlite3.connect("tarefas.db")
    return conexao

@app.route("/tarefas", methods=["GET"])
def listar():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM tarefas")
    dados = cursor.fetchall()
    lista = []
    for linha in dados:
        lista.append({"id": linha[0], "descricao": linha[1], "prioridade": linha[2]})
    return jsonify(lista)

@app.route("/tarefas", methods=["POST"])
def criar():
    dados = request.get_json()
    conexao = conectar()
    cursor = conexao.cursor()
    descricao = dados.get("descricao")
    prioridade = dados.get("prioridade", "normal")
    if not descricao:
        return jsonify({"Erro": "descrição não preenchida"}),400
    try:
        query = "INSERT INTO tarefas (descricao, prioridade) VALUES (?,?)",(descricao, prioridade)
        cursor.execute(query)
        conexao.commit()
        return jsonify(dados), 201
    except Exception as erro:
        return jsonify({f"Erro:": str(erro)}),400

@app.route("/tarefas/<id>", methods=["DELETE"])
def deletar(id):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("DELETE FROM tarefas WHERE id = ?", (id))
    conexao.commit()
    return jsonify({"mensagem": "Tarefa removida"})

@app.route("/tarefas/prioridade/<nivel>", methods=["GET"])
def filtrar_por_prioridade(nivel):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM tarefas WHERE prioridade =  ?", (nivel))
    dados = cursor.fetchall()
    lista = [{"id": l[0], "descricao": l[1], "prioridade": l[2]} for l in dados]
    return jsonify(lista)

if __name__ == "__main__":
    app.run(debug=True)