from notifications.notification import Notification


class EmailNotification(Notification):

    @property
    def channel(self):
        return "E-mail"

    def send(self):
        print("\nEnviando E-mail...")
        print("Destinatário:", self.recipient)
        print("Mensagem:", self.message)
        print("E-mail enviado com sucesso!")
        return True
