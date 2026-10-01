import sqlite3


class Database:

    def __init__(self):
        self.conexao = sqlite3.connect("database.db")
        self.cursor =self. conexao.cursor()
        self.cursor.execute("PRAGMA foreign_keys = ON")

        self.cursor.execute("""CREATE TABLE IF NOT EXISTS clientes (
        id INTEGER PRIMARY KEY,
        nome VARCHAR(45),
        email VARCHAR(45) UNIQUE,
        telefone VARCHAR(11)
        )"""
        )

        self.cursor.execute("""CREATE TABLE IF NOT EXISTS pacote (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome VARCHAR(25),
        descricao VARCHAR(45),
        preco_base REAL
        )""")

        self.cursor.execute("""CREATE TABLE IF NOT EXISTS proposta (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_cliente INTEGER,
        status INTEGER,
        data DATETIME,
        FOREIGN KEY (id_cliente) REFERENCES clientes (id)
        )""")

        self.cursor.execute("""CREATE TABLE IF NOT EXISTS proposta_pacote(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        proposta_conjunta INTEGER,
        id_proposta INTEGER,
        id_pacote INTEGER,
        FOREIGN KEY(id_proposta) REFERENCES proposta(id),
        FOREIGN KEY(id_pacote) REFERENCES pacote(id))""")

        self.conexao.commit()

    def consultar_valor_proposta_cliente(self,id_proposta):
        self.cursor.execute("SELECT pacote.preco_base FROM proposta_pacote INNER JOIN pacote ON proposta_pacote.id_pacote = pacote.id WHERE proposta_pacote.id_proposta = ?", (id_proposta,))
        res = self.cursor.fetchall()
        return res

    def salvar_status(self, novo_status, id_proposta):
        self.cursor.execute("UPDATE proposta SET status = ? WHERE id = ? ", (novo_status, id_proposta))
        
        if self.cursor.rowcount == 0:
            raise ValueError(f"Proposta {id_proposta} não encontrada ou já cancelada.")

        self.conexao.commit()
        return True

    def listar_propostas(self, id_proposta=None):
        if id_proposta is not None:
            self.cursor.execute("SELECT * FROM proposta WHERE id = ?",(id_proposta,))
            res = self.cursor.fetchall()
            return res
        else:
            self.cursor.execute("SELECT * FROM proposta")
            res = self.cursor.fetchall()
            return res

    def criar_proposta(self, id_cliente, id_pacote, status, data):
        try:
           
            self.cursor.execute(
                "INSERT INTO proposta (id_cliente, status, data) VALUES (?, ?, ?)",
                (id_cliente, status, data)
            )
            id_nova_proposta = self.cursor.lastrowid
            self.cursor.execute(
                "INSERT INTO proposta_pacote (id_proposta, id_pacote) VALUES (?, ?)", 
                (id_nova_proposta, id_pacote)
            )
            self.conexao.commit()
            return True
        except Exception:
            self.conexao.rollback()
            return False

    def criar_pacote(self,nome, descricao, preco_base):
        try:
            self.cursor.execute("INSERT INTO pacote (nome,descricao,preco_base) VALUES (?,?,?) ",(nome,descricao,preco_base))
            self.conexao.commit()
            return True
        except Exception:
            self.conexao.rollback()
            return False

    def editar_pacote(self, id_pacote, dados_novos):
        try:
            self.cursor.execute("SELECT nome, descricao, preco_base FROM pacote WHERE id = ?", (id_pacote,))
            pacote_atual = self.cursor.fetchone()
            
        
            if not pacote_atual:
                print(f"Pacote {id_pacote} não encontrado.")
                return False
                
            nome_atual, desc_atual, preco_atual = pacote_atual

           
            
            nome_final = dados_novos.get("nome", nome_atual)
            desc_final = dados_novos.get("descricao", desc_atual)
            preco_final = dados_novos.get("preco_base", preco_atual)


            self.cursor.execute("""UPDATE pacote SET nome = ?, descricao = ?, preco_base = ? WHERE id = ?""", (nome_final, desc_final, preco_final, id_pacote))
            self.conexao.commit()
            return True
            
        except Exception as e:
            self.conexao.rollback()
            print(f"Erro ao editar pacote parcial: {e}")
            return False