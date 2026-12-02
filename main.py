from factories.notification_factory import (
    EmailFactory,
    SMSFactory,
    PushFactory
)

from observers.console_observer import ConsoleObserver
from observers.history_observer import HistoryObserver
from services.notification_service import NotificationService


def main():

    service = NotificationService()

    console = ConsoleObserver()
    history = HistoryObserver()

    service.add_observer(console)
    service.add_observer(history)

    while True:

        print("\n===== NOTIFYHUB =====")
        print("1 - Enviar E-mail")
        print("2 - Enviar SMS")
        print("3 - Enviar Push")
        print("4 - Ver histórico")
        print("0 - Sair")

        option = input("Escolha uma opção: ")

        if option == "0":
            print("Sistema encerrado.")
            break

        elif option == "4":
            print("\n===== HISTÓRICO =====")

            if len(history.history) == 0:
                print("Nenhuma notificação enviada.")
            else:
                for notification in history.history:
                    print(
                        notification.channel,
                        "-",
                        notification.recipient
                    )

        elif option in ["1", "2", "3"]:

            recipient = input("Destinatário: ")
            message = input("Mensagem: ")

            if option == "1":
                factory = EmailFactory()

            elif option == "2":
                factory = SMSFactory()

            else:
                factory = PushFactory()

            notification = factory.create_notification(
                recipient,
                message
            )

            service.send_notification(notification)

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
