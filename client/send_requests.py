"Handles login and registration interactions with the server."


def send_requests(request_string, client_socket):
    encoded_string = request_string.encode("utf-8")
    client_socket.send(encoded_string)
    request_type = request_string.split("#")[0]

    if request_type == "Register" or request_type == "Login":
        token = client_socket.recv(1024).decode("utf-8")
        username, token_value = token.split(":")

        if username == "panic":
            print(token_value)
            return None

        return token

    if request_type == "Logout":
        server_reply = client_socket.recv(1024).decode("utf-8")
        status, message = server_reply.split(":")

        if status == "panic":
            print(message)
            return None

        return server_reply

    if request_type == "Deposit":
        server_reply = client_socket.recv(1024).decode("utf-8")
        return server_reply.split(":")[1]
