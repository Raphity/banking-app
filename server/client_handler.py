"Handles individual client connections. Receives requests, interprets commands and sends responses."

from account_manager import create_account, login
from authentication import logout


def handle_client(client_cocket, lock, data_path, server_instance):
    while True:
        message = client_cocket.recv(1024).decode("utf-8")

        # If the user sends message that is empty
        # don t treat the request
        if not message:
            break

        request_type, request_content = message.split("#")

        match request_type:
            case "Register":
                username, password = request_content.split("$")
                session_token = create_account(
                    username, password, lock, data_path, server_instance
                )
                encoded_string = session_token.encode("utf-8")
                client_cocket.send(encoded_string)
            case "Login":
                username, password = request_content.split("$")
                session_token = login(
                    username, password, lock, data_path, server_instance
                )
                encoded_string = session_token.encode("utf-8")
                client_cocket.send(encoded_string)
            case "Logout":
                username, token = request_content.split(":")
                with lock:
                    logout(username, token, server_instance)
            case "Deposit":
                pass
            case "Withdraw":
                pass
            case _:
                print(f"Error: Unknown request type: {request_type}")
