#CRUD simples em arquivo (desafio): Crie um pequeno sistema de "lista de tarefas" que persiste em tarefas.json. 
# Funções: adicionar_tarefa(descricao), listar_tarefas(), remover_tarefa(indice), salvar() e carregar(). Cada operação deve carregar o estado atual do arquivo,
#  aplicar a mudança, e salvar de volta — simulando (de forma simplificada) como um sistema real mantém dados entre execuções.
import json
import unittest
from unittest.mock import patch, mock_open
class Tarefas:

    def __init__(self):
        self.lista_tarefas = []
        self.caminho = "lista_tarefas.json"

    def adicionar_tarefa(self, descricao_tarefa):
        try:
            with open (self.caminho,"r") as arquivo:
                self.lista_tarefas = json.load(arquivo)
        except FileNotFoundError:
            self.lista_tarefas =[]

        self.lista_tarefas.append(descricao_tarefa)
        self.salvar_tarefas()

    def listar_tarefas(self):
        try:
            with open (self.caminho, "r") as arquivo:
                lista_tarefas = json.load(arquivo)
                return lista_tarefas
        except (FileNotFoundError, FileExistsError):
            self.lista_tarefas = []
            return self.lista_tarefas

    def remover_tarefa(self, descricao):
        try:
            with open (self.caminho, "r")as arquivo:
                self.lista_tarefas = json.load(arquivo)
                self.lista_tarefas.remove(descricao)
        except ValueError:
            return f"item não encontrado"
        except FileNotFoundError:
            return f"arquivo não encontrado"

    def salvar_tarefas(self):
        with open (self.caminho, "w") as arquivo:
            json.dump(self.lista_tarefas, arquivo, indent=4)

    def carregar_tarefas(self):
        try:
            with open (self.caminho, "r") as arquivo:
                lista = json.load(arquivo)
            return lista
        except ValueError:
            return f"lista está vazia"
        
class testeLista (unittest.TestCase):
    @patch("builtins.open", new_callable=mock_open, read_data='["Estudar Python"]')
    def teste_adicionar_tarefa(self, mock_arquivo):
        tarefas = Tarefas()
        tarefas.adicionar_tarefa("Fazer exercícios de POO")
        self.assertIn("Estudar Python", tarefas.lista_tarefas)
        self.assertIn("Fazer exercícios de POO", tarefas.lista_tarefas)
        self.assertEqual(len(tarefas.lista_tarefas), 2)


    @patch("builtins.open", new_callable=mock_open, read_data='["Estudar Python"]')
    def teste_listar_taefas(self, mock_arquivo):
        tarefas = Tarefas()
        resultado = tarefas.listar_tarefas()
        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado[0], "Estudar Python")

    @patch("builtins.open", new_callable=mock_open, read_data='["Estudar Python"]')
    @patch.object(Tarefas, 'salvar_tarefas') # Simula o salvamento para isolar o teste
    def teste_remover_tarefas(self, mock_salvar, mock_arquivo):
        tarefas = Tarefas()
        tarefas.remover_tarefa("Estudar Python")
        self.assertEqual(len(tarefas.lista_tarefas), 0)
        self.assertNotIn("Estudar Python", tarefas.lista_tarefas)   


"""tarefas = Tarefas()
tarefas.adicionar_tarefa("arrumar a cama")
tarefas.salvar_tarefas()
print(tarefas.listar_tarefas())
tarefas.remover_tarefa("arrumar a cama")
tarefas.salvar_tarefas()
print(tarefas.listar_tarefas())
print(tarefas.carregar_tarefas())
"""