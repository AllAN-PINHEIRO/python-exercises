from DataBase import Database
class Pacote:

    def __init__(self,nome, descricao, preco_base):
        self.nome = nome
        self.descricao = descricao
        self.preco_base = preco_base
        self.db = Database()

    def criar_pacote(self):
        res = self.db.criar_pacote(self.nome, self.descricao, self.preco_base)
        return res

    def editar_pacote(self, id_pacote, dados_novos):
        res = self.db.editar_pacote(id_pacote, dados_novos)
        return res


