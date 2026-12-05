#Crie uma API Flask com GET /status, retornando {"status": "online"}.
from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/status", methods=["GET"])
def status():
    return jsonify({"status": "online"})

#Crie POST /calculadora, esperando {"a": ..., "b": ..., "operacao": "soma"|"subtracao"}. Retorne o resultado, e 400 se operacao não for uma das duas opções válidas.

@app.route("/status/calculadora", methods=["POST"])
def calculadora():
    dados = request.get_json()
    if not dados or "a" not in dados or "b" not in dados or "operacao" not in dados:
         return jsonify({"erro": "operação invalida"}),400
    a = dados["a"]
    b = dados["b"]
    operacao = dados["operacao"]
    if operacao == "subtracao":
        return jsonify({"resultado": a-b})
    elif operacao == "soma":
        return jsonify({"resultado": a+b})
    else:
        return jsonify({"erro": "valores invalidos"}), 400
       

if __name__=="__main__":
    app.run(debug=True)