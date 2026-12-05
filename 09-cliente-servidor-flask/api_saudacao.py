#Primeira API própria: Crie uma API Flask simples com um endpoint GET /saudacao/<nome> que retorna {"mensagem": f"Olá, {nome}!"}. Rode o servidor e teste acessando pelo navegador.

from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/saudacao/<string:nome>", methods=["GET"])
def saudacao(nome):
    return jsonify({"mensagem": f"Olá, {nome}"})



if __name__ == "__main__":
    app.run(debug=True)
