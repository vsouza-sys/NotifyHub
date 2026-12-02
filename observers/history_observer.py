from observers.observer import Observer


class HistoryObserver(Observer):

    def __init__(self):
        self.history = []

    def update(self, notification):
        self.history.append(notification)

        print("Notificação adicionada ao histórico.")
 