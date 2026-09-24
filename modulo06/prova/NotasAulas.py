#Escreva um pequeno sistema de "notas de aula" que salva e carrega de um arquivo notas.json: uma função adicionar_nota(materia, nota) que guarda a nota associada à matéria 
# (uma matéria pode ter várias notas, use uma lista como valor), e uma função media_por_materia(materia) que retorna a média das notas daquela matéria. 
# Trate o caso do arquivo não existir ainda (comece com um dicionário vazio).

import json
class Erro(Exception):
    pass
class Nota:

    def __init__(self):
        self.dicionario = {}
        self.caminho = "notas.json"


    def arquivo_notas(self):
        try:
            with open (self.caminho,"r") as arquivo:
                self.dicionario = json.load(arquivo)
                return self.dicionario
        except FileNotFoundError:
            with open (self.caminho,"w") as arquivo:
                json.dump(self.dicionario, arquivo, indent=4)
                return self.dicionario

    def adicionar_nota(self, materia,notas):
        self.dicionario = self.arquivo_notas()
        if materia in self.dicionario:
            lista_notas = self.dicionario[materia]
            lista_notas.extend(notas)
            self.dicionario[materia] = lista_notas
        else:
            self.dicionario[materia] = list(notas)

        self.salvar_notas()

    def media_por_materia(self, materia):
        self.dicionario = self.arquivo_notas()
        print(self.dicionario)
        if materia not in self.dicionario:
            raise ValueError(f"Nenhuma nota registrada para a matéria {materia}")
        lista_notas = self.dicionario[materia]
        return sum(lista_notas) / len(lista_notas)
    
    def salvar_notas(self):
        try:
            with open(self.caminho, "w") as arquivo:
                json.dump(self.dicionario, arquivo, indent=4)
        except ValueError:
            self.dicionario = {}
            return self.dicionario

        

nota = Nota()

nota.adicionar_nota("matematica", [3, 4, 5])   

try:
    print(nota.media_por_materia("matematica"))  
except ValueError as erro:
    print(erro)

try:
    print(nota.media_por_materia("ingles"))         
except ValueError as erro:
    print(erro)