#Escrita e leitura básica: Crie um programa que peça 5 nomes ao usuário e salve cada um em uma linha de um arquivo nomes.txt. Depois, leia o arquivo e imprima todos os nomes, numerados (1. Nome, 2. Nome, etc.).
import json

def salvar_nomes(lista_nomes, caminho="nomes.txt"):
    with open (caminho, "w") as arquivo:
        for nome in lista_nomes:
            arquivo.write(nome + "\n")

def carregar_nomes(caminho="nomes.txt"):
    try:
        with open(caminho, "r") as arquivo:
            return [linha.strip() for linha in arquivo]
    except FileNotFoundError:
        return []
                
    except FileNotFoundError:
        return []

def solicita_nomes():
    lista_nomes = []
    for i in range(5):
        nome = input("insira um nome:")
        lista_nomes.append(nome)
    return lista_nomes

lista = solicita_nomes()
salvar_nomes(lista)
nomes_carregados = carregar_nomes()
for posicao, nome in enumerate(nomes_carregados, start=1):
    print(f"{posicao}. {nome}")
