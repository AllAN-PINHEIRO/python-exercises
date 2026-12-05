#Escreva uma função contar_linhas(caminho) que lê um arquivo de texto e retorna quantas linhas ele tem, 
# tratando o caso de arquivo inexistente com uma exceção personalizada ArquivoNaoEncontradoError (reaproveitando o que você aprendeu no Módulo 5).

import json

class TratamentoDeErroArquivo(Exception):
    pass

class leitura:

    def __init__(self):
        self.caminho = "texto.txt"

    def contar_linhas(self):
        try:
            with open(self.caminho, "r") as arquivo:
                contador = 0
                for linha  in arquivo:
                    contador += 1

            return contador
        except FileNotFoundError:
            raise TratamentoDeErroArquivo (f"Arquivo {self.caminho} não encontrado")

ler = leitura()
try:
    print(ler.contar_linhas())
except TratamentoDeErroArquivo as erro:
    print(erro)