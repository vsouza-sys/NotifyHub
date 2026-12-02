from notifications.notification import Notification


class SMSNotification(Notification):

    @property
    def channel(self):
        return "SMS"

    def send(self):
        print("\nEnviando SMS...")
        print("Telefone:", self.recipient)
        print("Mensagem:", self.message)
        print("SMS enviado com sucesso!")
        return True
