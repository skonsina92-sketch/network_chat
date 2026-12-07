
import socket
import threading

HOST = "0.0.0.0"
PORT = 12345

clients = []
lock = threading.Lock()


def broadcast(message, sender=None):
    with lock:
        for client in clients[:]:
            if client != sender:
                try:
                    client.sendall(message)
                except OSError:
                    clients.remove(client)


def handle_client(client, address):
    print(f"Подключился пользователь: {address}")

    try:
        username = client.recv(1024).decode("utf-8").strip()

        if not username:
            username = str(address)

        broadcast(f"{username} подключился к чату\n".encode("utf-8"), client)
        print(f"{username} вошёл в чат")

        while True:
            data = client.recv(1024)

            if not data:
                break

            message = f"{username}: ".encode("utf-8") + data
            print(message.decode("utf-8").strip())
            broadcast(message, client)

    except OSError:
        pass

    finally:
        with lock:
            if client in clients:
                clients.remove(client)

        broadcast(f"{username} покинул чат\n".encode("utf-8"))
        client.close()
        print(f"{username} отключился")


def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(5)

    print(f"Сервер запущен на порту {PORT}")
    print("Ожидание подключений...")

    try:
        while True:
            client, address = server.accept()

            with lock:
                clients.append(client)

            thread = threading.Thread(
                target=handle_client,
                args=(client, address)
            )
            thread.start()

    except KeyboardInterrupt:
        print("\nСервер остановлен")

    finally:
        server.close()


if __name__ == "__main__":
    start_server()
