from flask import Flask, jsonify, request
from Proposta import Proposta, StatusProposta
from Pacote import Pacote # Não esqueça de importar a classe Pacote

app = Flask(__name__)

@app.route("/proposta", methods=["GET"])
def listar_proposta():
    proposta = Proposta()
    lista_proposta = proposta.listar_propostas()
    return jsonify(lista_proposta)

@app.route("/inserir_proposta", methods=["POST"])
def inserir_proposta_rota():
    dados = request.get_json()
    
    
    if not all(k in dados for k in ("id_cliente", "id_pacote", "data")):
        return jsonify({"erro": "Os campos 'id_cliente', 'id_pacote' e 'data' são obrigatórios."}), 400

    proposta = Proposta()
    try:
        proposta.criar_proposta(dados)
        return jsonify({"mensagem": "criada com sucesso!"}), 201
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400

@app.route("/mudar_status/<int:id_proposta>", methods=["PUT"])
def alterar_status(id_proposta):
    dados = request.get_json()
    novo_status = dados.get("status")
    if novo_status is None:
        return jsonify({"Erro": "numero do status é obrigatorio"}), 400

    proposta = Proposta()

    try:
        status_enum = StatusProposta(novo_status)
        proposta.alterar_status(status_enum, id_proposta)
        return jsonify({"mensagem": f"Status da proposta {id_proposta} sucesso!"}), 200
    except ValueError as erro:
        return jsonify({"erro": str(erro)}), 400


@app.route("/pacote", methods=["POST"])
def criar_pacote_rota():
    dados = request.get_json()

    if not all(k in dados for k in ("nome", "descricao", "preco_base")):
        return jsonify({"erro": "Os campos 'nome', 'descricao' e 'preco_base' são obrigatórios."}), 400
        
    pacote = Pacote(nome=dados["nome"], descricao=dados["descricao"], preco_base=dados["preco_base"])
    res = pacote.criar_pacote()
    
    if res:
        return jsonify({"mensagem": "Pacote criado com sucesso!"}), 201
    return jsonify({"erro": "Falha interna ao criar pacote."}), 500

@app.route("/pacote/<int:id_pacote>", methods=["PUT", "PATCH"])
def editar_pacote_rota(id_pacote):
    dados = request.get_json()
    
    
    pacote = Pacote(nome=None, descricao=None, preco_base=None)
    sucesso = pacote.editar_pacote(id_pacote, dados)
    
    if sucesso:
        return jsonify({"mensagem": f"Pacote {id_pacote} atualizado com sucesso!"}), 200
    return jsonify({"erro": "Falha ao atualizar pacote ou pacote não encontrado no sistema."}), 400


if __name__ == "__main__":
    app.run(debug=True)