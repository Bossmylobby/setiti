import socket

HOST = '127.0.0.1'
PORT = 65432

def start_client():
    # Создаем TCP/IP сокет
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        # Подключаемся к серверу
        client_socket.connect((HOST, PORT))
        print(f"[CLIENT] Подключение к {HOST}:{PORT} установлено.")

        # Отправляем сообщение
        message = "Привет, сервер! Это тестовое сообщение."
        print(f"[CLIENT] Отправка: {message}")
        client_socket.sendall(message.encode('utf-8'))

        # Получаем ответ
        data = client_socket.recv(1024)
        response = data.decode('utf-8')
        print(f"[CLIENT] Ответ от сервера: {response}")

if __name__ == "__main__":
    start_client()