#GET + POST na mesma URL, com lista em memória: Crie uma pequena lista de "recados" em memória. 
#GET /recados lista todos. POST /recados adiciona um novo (validando que veio o campo texto).

from flask import Flask,request,jsonify

app = Flask(__name__)

recado = [
    "buscar seu amor"
]

@app.route("/recado", methods=["GET"])
def listar_recados():
    return jsonify(recado)


@app.route("/recado", methods=["POST"])
def inserir_recado():
    dados = request.get_json()
    if not dados or "texto" not in dados:
        return jsonify({"erro:": "dado vazio"}), 400
    recado.append(dados)
    return jsonify(recado)

#DELETE com tratamento de índice inválido: No mesmo sistema de recados do exercício 4, adicione DELETE /recados/<int:indice>. 
# Se o índice não existir na lista, responda 404 com mensagem clara, em vez de deixar o programa quebrar com IndexError.

@app.route("/recado/<int:indice>", methods=["DELETE"])
def deleta_recado(indice):
    if indice < 0 or indice >= len(recado):
        return ({"erro": "indice não encontrado"}), 404
    recado.pop(indice)
    return jsonify({"mensagem": "Deletado com sucesso", "removido": recado}), 200


if __name__ == "__main__":
    app.run(debug=True)