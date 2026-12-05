#Lendo JSON de volta: Carregue o usuario.json do exercício anterior, imprima os dados, e altere um dos valores (ex: a idade), salvando de volta no mesmo arquivo.
import json

def carregar_usuario(caminho="usuario.json"):
    with open (caminho,"r") as arquivo:
        usuario = json.load(arquivo)
    return usuario

def alterar_usuario(usuario, caminho="usuario.json"):
    with open (caminho, "w") as arquivo:
        usuario["idade"] = 26
        json.dump(usuario, arquivo, indent=4)
    


usuario =carregar_usuario()
print(usuario)
"""
usuario["idade"] = 26
print(usuario)"""

alterar_usuario(usuario)

