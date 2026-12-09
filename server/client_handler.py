"Handles individual client connections. Receives requests, interprets commands and sends responses."

from account_manager import create_account, login
from authentication import logout
from transaction_manager import deposit


def validate_request(request):
    if request.count("#") != 1 or request.count("$") != 1:
        return False
    return True


def handle_client(client_socket, lock, data_path, server_instance):
    while True:
        message = client_socket.recv(1024).decode("utf-8")

        # If the user sends message that is empty
        # don t treat the request
        if not message:
            break

        if not validate_request(message):
            error_reply = "panic:Invalid request"
            client_socket.send(error_reply.encode("utf-8"))
            break

        request_type, request_content = message.split("#")

        match request_type:
            case "Register":
                username, password = request_content.split("$")
                session_token = create_account(
                    username, password, lock, data_path, server_instance
                )
                encoded_string = session_token.encode("utf-8")
                client_socket.send(encoded_string)
            case "Login":
                username, password = request_content.split("$")
                session_token = login(
                    username, password, lock, data_path, server_instance
                )
                encoded_string = session_token.encode("utf-8")
                client_socket.send(encoded_string)
            case "Logout":
                request_content = request_content[:-1]
                result_string = ""
                username, token = request_content.split(":")
                with lock:
                    result_string = logout(username, token, server_instance)
                client_socket.send(result_string.encode("utf-8"))
            case "Deposit":
                request_content = request_content[:-1]
                token, amount = request_content.split("*")
                result_string = deposit(token, lock, server_instance, amount)
                return client_socket.send(result_string.encode("utf-8"))
            case "Withdraw":
                pass
            case "Transfer":
                pass
            case _:
                print(f"Error: Unknown request type: {request_type}")
