
import socket
import threading

HOST = "127.0.0.1"
PORT = 12345


def receive_messages(client):
    while True:
        try:
            message = client.recv(1024)

            if not message:
                print("\nСоединение с сервером закрыто")
                break

            print("\n" + message.decode("utf-8").strip())

        except OSError:
            break


def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect((HOST, PORT))

        print("Подключение к серверу успешно!")

        username = input("Введите ваше имя: ")
        client.sendall(username.encode("utf-8"))

        thread = threading.Thread(
            target=receive_messages,
            args=(client,),
            daemon=True
        )
        thread.start()

        print("Вы вошли в чат!")
        print("Для выхода введите /exit")

        while True:
            message = input()

            if message == "/exit":
                break

            if message.strip():
                client.sendall(message.encode("utf-8"))

    except ConnectionRefusedError:
        print("Не удалось подключиться. Проверьте, запущен ли сервер.")

    except OSError as error:
        print(f"Ошибка соединения: {error}")

    finally:
        client.close()
        print("Вы отключились от чата")


if __name__ == "__main__":
    start_client()
