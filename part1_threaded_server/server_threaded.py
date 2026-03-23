import socket
import threading

def handle_client(conn, addr):
    """Обработка клиента в отдельном потоке"""
    print("New connection:", addr)
    try:
        while True:
            data = conn.recv(1024)
            if not data:
                break
            message = data.decode()
            print("Received from {}: {}".format(addr, message))
            conn.sendall(data)
            if message == "exit":
                break
    finally:
        print("Closing connection:", addr)
        conn.close()

def main():
    ss = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    ss.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    ss.bind(("0.0.0.0", 4444))
    ss.listen(5)
    print("Threaded server listening on 0.0.0.0:4444")

    while True:
        conn, addr = ss.accept()
        # Для каждого клиента создаём отдельный поток
        # Основной поток сразу возвращается к accept()
        client_thread = threading.Thread(target=handle_client, args=(conn, addr))
        client_thread.daemon = True  # Поток завершится при выходе из программы
        client_thread.start()

if __name__ == "__main__":
    main()
