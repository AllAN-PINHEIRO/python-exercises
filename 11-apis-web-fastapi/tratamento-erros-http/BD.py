import sqlite3

con = sqlite3.connect("bancoSimulado")
cur = con.cursor()

def criandotabela():
    cur.execute("CREATE TABLE IF NOT EXISTS estoque(nome, quantidade,preco)")

def inserindoDados():
    cur.execute("""INSERT INTO estoque VALUES ('Notebook',5,3500.0),('Mouse',20,80.00)""")
    con.commit()

def selectProduto(nome):
    res = cur.execute("SELECT * FROM estoque WHERE nome = ?",(nome,))
    return res.fetchall()
    
def atualizarEstoque(nome,quantidade):
    cur.execute("""UPDATE estoque SET quantidade = ? WHERE nome = ?""", (quantidade,nome))

atualizarEstoque("Notebook", 2)
print(selectProduto("Notebook"))