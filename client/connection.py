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
            go_on = "yes#yes"

            while "stop" != go_on:
                request_string = menu(username, token)
                action, content = request_string.split("#")

                if "panic" == action:
                    print(content)
                elif "stop" == action:
                    print(content)
                    go_on = "stop"
                else:
                    server_reply = send_requests(request_string, client_socket)
                    result, message = request_string.split("#")

                    if server_reply is not None and action in ("Login", "Register"):
                        token = server_reply

                    if action == "Logout" and server_reply is not None:
                        token = ""
                        print(server_reply)

                    if result == "panic":
                        print(message)

                    if action == "Deposit":
                        print(server_reply)

    except Exception as e:
        raise e
