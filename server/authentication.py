"handles session tokens"

import secrets
import string


def create_session(username, server_instance):
    random_string = string.ascii_letters + string.digits
    session_token = "".join(secrets.choice(random_string) for _ in range(32))
    server_instance.active_connections[username] = session_token
    full_client_token = f"{username}:{session_token}"

    return full_client_token


def logout(username, token, server_instance):
    if server_instance.active_connections[username] == token:
        server_instance.active_connections.pop(username)
    return "successful:logout"
