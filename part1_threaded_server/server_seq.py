import socket

HOST = "0.0.0.0"
PORT = 4444

def handle_client(conn, addr):
    print("Connected:", addr)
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
    ss.bind((HOST, PORT))
    ss.listen(5)
    print("Sequential server listening on {}:{}".format(HOST, PORT))

    while True:
        conn, addr = ss.accept()
        # Blocking: we stay inside handle_client until this client is done
        handle_client(conn, addr)

if __name__ == "__main__":
    main()
