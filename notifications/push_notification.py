from notifications.notification import Notification


class PushNotification(Notification):

    @property
    def channel(self):
        return "Push"

    def send(self):
        print("\nEnviando Push Notification...")
        print("Destinatário:", self.recipient)
        print("Mensagem:", self.message)
        print("Notificação Push enviada com sucesso!")
        return True
