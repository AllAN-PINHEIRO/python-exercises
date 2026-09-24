#POST com validação: Crie POST /cadastro, esperando um corpo {"nome": "...", "idade": ...}. 
# Se faltar nome ou idade, responda 400 com uma mensagem clara. Se os dois vierem, responda 201 com os dados recebidos.

from flask import Flask,request,jsonify

app = Flask(__name__)
cadastro = []


@app.route("/cadastro", methods=["POST"])
def criando_cadastro():
    dados = request.get_json()
    if not dados or "idade" not in dados or "nome" not in dados:
        return jsonify({"erro":"dados faltantes ou não preenchidos"}),400
    
    cadastro.append(dados)
    return jsonify(dados),201




if __name__ == "__main__":
    app.run(debug=True)