#Crie uma classe abstrata Notificacao com o método abstrato enviar(mensagem). 
# Crie três subclasses: NotificacaoEmail, NotificacaoSMS e NotificacaoPush, cada uma implementando enviar de forma diferente (print descrevendo o envio).

from abc import ABC, abstractmethod

class Notificacao(ABC):

    @abstractmethod
    def enviar(self, mensagem):
        pass
