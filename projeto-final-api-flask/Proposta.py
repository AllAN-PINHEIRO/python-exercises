from enum import Enum
from DataBase import Database

class StatusProposta(Enum):
    RASCUNHO = 0
    ENVIADO = 1
    CONFIRMADO = 2
    CANCELADO = 3


class Proposta:

    def __init__(self, status: StatusProposta = StatusProposta.RASCUNHO, data=None):
        self.status = status 
        self.data = data
        self.db = Database()
    
    def calcular_valor_total_proposta(self,id_proposta):
        lista_pacote = self.db.consultar_valor_proposta_cliente(id_proposta)
        total_proposta = sum(item[0] for item in lista_pacote)
        return total_proposta
    
    def alterar_status(self, novo_status, id_proposta):
            busca = self.db.listar_propostas(id_proposta)
            if not busca:
                raise ValueError(f"A proposta ID {id_proposta} não foi encontrada no banco.")
                
           
            status_atual = busca[0][2] 
            
            if status_atual == StatusProposta.CANCELADO.value:
                raise ValueError("Um evento cancelado não pode ter seu status alterado")
            else:
                self.status = novo_status
                
                res = self.db.salvar_status(self.status.value, id_proposta)
                return res
       
    def listar_propostas(self,id_proposta=None):
        return self.db.listar_propostas(id_proposta)
   
    def criar_proposta(self, dados):
        campos_obrigatorios = ["id_cliente", "id_pacote", "data"]
        for campo in campos_obrigatorios:
            if campo not in dados:
                raise ValueError(f"O campo '{campo}' é obrigatório para criar a proposta.")

        resultado = self.db.criar_proposta(
            dados["id_cliente"], 
            dados["id_pacote"],
            self.status.value, 
            dados["data"]
        )
        return resultado
