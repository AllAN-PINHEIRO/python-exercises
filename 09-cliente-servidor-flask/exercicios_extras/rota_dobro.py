#Rota simples com parâmetro de URL: Crie GET /dobro/<int:numero>, retornando {"numero": numero, "resultado": numero * 2}.
from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/dobro/<int:numero>", methods=["GET"])
def calcula_dobro(numero):
    return jsonify({"numero": numero, "resultado": numero * 2})

#Rota com múltiplos parâmetros: Crie GET /soma/<int:a>/<int:b>, retornando {"resultado": a + b}. Teste acessando pelo navegador com números diferentes.
@app.route("/soma/<int:a>/<int:b>")
def soma(a,b):
    return jsonify({"resultado": a+b})

if __name__ == "__main__":
    app.run(debug=True)