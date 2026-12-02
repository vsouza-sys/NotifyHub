class NotificationService:

    def __init__(self):
        self.observers = []

    def add_observer(self, observer):
        self.observers.append(observer)

    def remove_observer(self, observer):
        if observer in self.observers:
            self.observers.remove(observer)

    def notify_observers(self, notification):
        for observer in self.observers:
            observer.update(notification)

    def send_notification(self, notification):
        result = notification.send()

        if result:
            self.notify_observers(notification)
