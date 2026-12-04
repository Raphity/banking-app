"Establishes the TCP connection, sends requests and receives responses."

from socket import socket, AF_INET, SOCK_STREAM
from menu import menu
from send_requests import send_requests


def start_connection(server_ip, server_port):

    try:
        with socket(AF_INET, SOCK_STREAM) as client_socket:
            server_info = (server_ip, server_port)
            client_socket.connect(server_info)
            print(f"Connected to server on port {server_port}")
            username = ""
            token = ""
            go_on = "yes"
            request_string = menu(username, token)
            token = send_requests(request_string, client_socket)
            print(f"token: {token}")

            while "stop" != go_on:
                request_string = menu(username, token)
                answer = send_requests(request_string, client_socket)

                if answer != None:
                    token = answer

    except Exception as e:
        raise e
