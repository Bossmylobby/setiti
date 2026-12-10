import socket

HOST = '127.0.0.1'  # localhost
PORT = 65432        # Порт для прослушивания

def start_server():
    # Создаем TCP/IP сокет
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        # Привязываем сокет к адресу и порту
        server_socket.bind((HOST, PORT))
        # Начинаем прослушивание (ожидание подключений)
        server_socket.listen()
        print(f"[SERVER] Сервер запущен на {HOST}:{PORT}")
        print("[SERVER] Ожидание подключения клиента...")

        # Принимаем подключение
        conn, addr = server_socket.accept()
        with conn:
            print(f"[SERVER] Подключен клиент: {addr}")
            while True:
                # Получаем данные от клиента (до 1024 байт)
                data = conn.recv(1024)
                if not data:
                    break
                # Декодируем байты в строку и выводим
                message = data.decode('utf-8')
                print(f"[SERVER] Получено сообщение: {message}")
                
                # Отправляем ответ обратно клиенту
                response = f"Сервер получил ваше сообщение: '{message}'"
                conn.sendall(response.encode('utf-8'))

if __name__ == "__main__":
    start_server()