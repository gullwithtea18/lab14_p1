import socket
import threading
import time

def scan_port(host, port, results, lock, timeout=0.5):
    """Проверка порта с сохранением результата в общий список"""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        sock.connect((host, port))
        is_open = True
    except (socket.timeout, ConnectionRefusedError, OSError):
        is_open = False
    finally:
        sock.close()

    if is_open:
        # Защищаем общий список блокировкой
        with lock:
            results.append(port)

def main():
    host = input("Host to scan (e.g. 127.0.0.1): ").strip()
    start_port = 4440
    end_port = 4450

    # Создаём общий список для результатов и блокировку
    results = []
    lock = threading.Lock()
    threads = []

    print("Threaded scan of {} ports {}-{}...".format(host, start_port, end_port))
    t0 = time.time()

    # Создаём и запускаем поток для каждого порта
    for port in range(start_port, end_port + 1):
        t = threading.Thread(target=scan_port, args=(host, port, results, lock))
        t.start()
        threads.append(t)

    # Ждём завершения всех потоков
    for t in threads:
        t.join()

    t1 = time.time()

    # Выводим результаты
    print("\nOpen ports:")
    for port in sorted(results):
        print(f"  Port {port} is open")

    print(f"\nScan completed in {t1 - t0:.2f} seconds")

if __name__ == "__main__":
    main()
