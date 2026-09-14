#Abstração: Crie uma classe abstrata MetodoPagamento com um método abstrato processar(valor). 
# Crie duas subclasses, Pix e CartaoCredito, cada uma implementando processar(valor) de forma diferente (pode ser só um print diferente para cada). 
# Tente instanciar MetodoPagamento diretamente e confirme que dá erro.
from abc import ABC, abstractmethod

class MetodoPagamento(ABC):

    def __init__(self, valor):
        self.valor = valor

    @abstractmethod
    def processar(self, valor):
        pass

