"Creates the TCP socket, binds to an IP/port, listens for connections and accepts clients."

from socket import socket, AF_INET, SOCK_STREAM
from config import Server


def start_server(ip_address, port, max_connections, data_path):
    """
    start the server instance
    """
    server_instance = Server(ip_address, port, max_connections, data_path)

    try:
        with socket(AF_INET, SOCK_STREAM) as server_socket:
            secket_elements = (server_instance.ip_address, server_instance.port)
            server_socket.bind(secket_elements)
            server_socket.listen()
            print(f"Server listenning on port {server_instance.port}")
            current_connections = 0

            while current_connections < server_instance.max_connections:
                client_socket, _ = server_socket.accept()
                current_connections += 1

    except Exception as e:
        print("Server crashed!")
        raise e
