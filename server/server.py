"Creates the TCP socket, binds to an IP/port, listens for connections and accepts clients."

from socket import socket, AF_INET, SOCK_STREAM
import threading
from threading import Thread, Lock
from config import Server
from client_handler import handle_client


def start_server(ip_address, port, max_connections, data_path):
    """
    start the server instance
    """
    active_connections = {}
    connected_clients = {}
    server_instance = Server(
        ip_address,
        port,
        max_connections,
        data_path,
        active_connections,
        connected_clients,
    )

    try:
        with socket(AF_INET, SOCK_STREAM) as server_socket:
            secket_elements = (server_instance.ip_address, server_instance.port)
            server_socket.bind(secket_elements)
            server_socket.listen()
            print(f"Server listenning on port {server_instance.port}")
            print(f"Server is allowing max {server_instance.max_connections} clients")
            current_connections = 0
            lock = threading.Lock()

            while True:
                if current_connections <= server_instance.max_connections:
                    client_socket, _ = server_socket.accept()
                    server_instance.add_client(client_socket)
                    print(f"Connected: {client_socket}")
                    current_connections += 1
                    client_thread = Thread(
                        target=handle_client,
                        args=(client_socket, lock, data_path, server_instance),
                        daemon=True,
                    )
                    client_thread.start()

    except ConnectionResetError:
        print("Client disconnected")

    except OSError as e:
        print(f"Socket error: {e}")

    except Exception as e:
        print("Server crashed!")
        raise e
