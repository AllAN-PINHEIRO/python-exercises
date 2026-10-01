import requests

class RequisicaoAPI:
    def __init__(self, url_base="http://127.0.0.1:5000"):
        self.url_base = url_base

    def listar_propostas(self):
        url_completa = f"{self.url_base}/proposta"
        
        try:
            resposta = requests.get(url_completa, timeout=5)
            
            if resposta.status_code == 200:
                dados = resposta.json()
                print(dados)
                return dados
            else:
                print(f"Erro ao tentar listar as propostas. Status: {resposta.status_code}")
                return None
                
        except requests.exceptions.RequestException as erro:
            print(f"Falha na conexão com o servidor: {erro}")
            return None

    def inserir_proposta(self):
        url_completa = f"{self.url_base}/inserir_proposta"
        nova_proposta = {
            "id_cliente": 1, 
            "id_pacote": 2,
            "data": "2026/10/11"
        }
        resposta = requests.post(url_completa, json=nova_proposta)
        print(f"Status: {resposta.status_code}")
        return resposta.json()

    def alterar_status(self, id_proposta, novo_status):
        url_completa = f"{self.url_base}/mudar_status/{id_proposta}"
        dados_atualizacao = {
            "status": novo_status
        }
        resposta = requests.put(url_completa, json=dados_atualizacao)
        if resposta.status_code == 200:
            print("Sucesso:", resposta.json())
        else:
            print(f"Falha (Status {resposta.status_code}):", resposta.json())

api = RequisicaoAPI()
api.listar_propostas()