from abc import ABC, abstractmethod


class Notification(ABC):

    def __init__(self, recipient, message):
        self.recipient = recipient
        self.message = message

    @abstractmethod
    def send(self):
        pass

    @property
    @abstractmethod
    def channel(self):
        pass
 