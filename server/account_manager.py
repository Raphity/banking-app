"Creates accounts, retrieves account information and manages account-related operations."

import json
from argon2 import PasswordHasher
from authentication import create_session


def login(username, password, lock, data_path, server_instance, client_socket):

    password_hasher = PasswordHasher()
    argon2_hash = ""

    with (
        lock,
        open(f"{data_path}/accounts.json", "r", encoding="utf-8") as account_file,
    ):
        users = json.load(account_file)

        for user in users["users"]:
            if user["username"] == username:
                argon2_hash = str(user["hash"])
                break

    if not argon2_hash:
        return f"panic:user {username} does not exists"

    try:
        password_hasher.verify(argon2_hash, password)
    except Exception as e:
        server_instance.connected_clients[client_socket] += 1
        return "panic:wrong password"

    with lock:
        session_token = create_session(username, server_instance)
        server_instance.connected_clients[client_socket] = 0

    return session_token


def create_account(username, password, lock, data_path, server_instance):

    password_hasher = PasswordHasher()
    argon2_hash = password_hasher.hash(password)
    credentials = {"username": username, "hash": argon2_hash}

    with (
        lock,
        open(f"{data_path}/accounts.json", "r+", encoding="utf-8") as account_file,
    ):
        users = json.load(account_file)

        for user in users["users"]:
            if user["username"] == username:
                return f"panic:username {username} is taken"

        users["users"].append(credentials)
        account_file.seek(0)
        json.dump(users, account_file, indent=4)
        account_file.truncate()
        session_token = create_session(username, server_instance)

    return session_token
