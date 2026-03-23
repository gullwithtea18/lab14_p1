import socket

HOST = "127.0.0.1"
PORT = 4444

def main():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((HOST, PORT))
    print("Connected to {}:{}".format(HOST, PORT))

    try:
        while True:
            msg = input("Enter message (or 'exit'): ")
            if not msg:
                continue
            sock.sendall(msg.encode())
            if msg == "exit":
                break
            data = sock.recv(1024)
            if not data:
                print("Server closed connection")
                break
            print("Echo from server:", data.decode())
    finally:
        sock.close()

if __name__ == "__main__":
    main()
