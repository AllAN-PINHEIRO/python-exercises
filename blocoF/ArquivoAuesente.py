#Tratamento de arquivo ausente: Escreva uma função ler_arquivo(caminho) que tenta ler e retornar o conteúdo de um arquivo, 
# mas captura FileNotFoundError e retorna uma mensagem amigável em vez de deixar o programa quebrar. Teste com um arquivo que existe e outro que não existe.
import json

def ler_arquivo(caminho):
    try:
        with open(caminho, "r") as arquivo:
            return arquivo.read()
    except FileNotFoundError:
        return f"arquivo não encontrado"

print(ler_arquivo(caminho="nomes.txt"))
print(ler_arquivo(caminho="teste.txt"))