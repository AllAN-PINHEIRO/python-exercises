#Rota com múltiplos parâmetros: Crie GET /soma/<int:a>/<int:b>, retornando {"resultado": a + b}. Teste acessando pelo navegador com números diferentes.

from flask import Flask, jsonify, request

app = Flask(__name__)

#Rota com múltiplos parâmetros: Crie GET /soma/<int:a>/<int:b>, retornando {"resultado": a + b}. Teste acessando pelo navegador com números diferentes.
@app.route("/soma/<int:a>/<int:b>")
def soma(a,b):
    return jsonify({"resultado": a+b})
