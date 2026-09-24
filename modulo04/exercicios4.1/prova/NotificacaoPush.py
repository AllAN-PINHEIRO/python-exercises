from Notificacao import Notificacao

# Crie três subclasses: NotificacaoEmail, NotificacaoSMS e NotificacaoPush, cada uma implementando enviar de forma diferente (print descrevendo o envio).

class NotificacaoPush(Notificacao):

    def enviar(self,mensagem):
        return f"{mensagem} foi  enviado por Push"
    

    
