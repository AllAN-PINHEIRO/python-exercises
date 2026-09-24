#Salvando um dicionário como JSON: Crie um dicionário representando um usuário (nome, idade, email) 
# e salve como usuario.json usando json.dump com indent=4. Abra o arquivo gerado num editor de texto pra conferir a formatação.

import json

usuario = {
    "nome": "Allan",
    "idade": 25,
    "email": "allanEmail@allan.com"
}

def salvar_usuario(dic_usuario, caminho="usuario.json"):
    with open (caminho, "w") as arquivo:
        json.dump(dic_usuario, arquivo, indent=4)


salvar_usuario(usuario)