"Establishes the TCP connection, sends requests and receives responses."

from socket import socket, AF_INET, SOCK_STREAM
from menu import menu


def start_connection(server_ip, server_port):

    try:
        with socket(AF_INET, SOCK_STREAM) as client_socket:
            server_info = (server_ip, server_port)
            client_socket.connect(server_info)
            print(f"Connected to server on port {server_port}")
            menu()

    except Exception as e:
        raise e
