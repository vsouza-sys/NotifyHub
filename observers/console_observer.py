from observers.observer import Observer


class ConsoleObserver(Observer):

    def update(self, notification):
        print("\nRegistro no sistema:")
        print("Canal:", notification.channel)
        print("Destinatário:", notification.recipient)
        print("Status: Enviado")
