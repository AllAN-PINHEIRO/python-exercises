#Contexto: você recebeu esta função de um sistema de login em produção, junto com um alerta de segurança informal de um colega: "acho que tem algo errado aqui, mas não sei exatamente o quê — dá uma olhada?"


import sqlite3

def autenticar_usuario(email, senha):
    conexao = sqlite3.connect("usuarios.db")
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM usuarios WHERE email = ? AND senha = ?", (email,senha))
    resultado = cursor.fetchone()
    conexao.close()
    if resultado:
        return True
    return False