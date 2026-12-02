from abc import ABC, abstractmethod

from notifications.email_notification import EmailNotification
from notifications.sms_notification import SMSNotification
from notifications.push_notification import PushNotification


class NotificationFactory(ABC):

    @abstractmethod
    def create_notification(self, recipient, message):
        pass


class EmailFactory(NotificationFactory):

    def create_notification(self, recipient, message):
        return EmailNotification(recipient, message)


class SMSFactory(NotificationFactory):

    def create_notification(self, recipient, message):
        return SMSNotification(recipient, message)


class PushFactory(NotificationFactory):

    def create_notification(self, recipient, message):
        return PushNotification(recipient, message)
