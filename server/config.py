"Contains server configuration such as IP address, port, maximum connections and data paths."


class Server:
    """
    Server constructor defines ip port max_conn, data_path
    """

    def __init__(
        self,
        ip_address,
        port,
        max_connections,
        data_path,
        active_connections,
        connected_clients,
    ):
        """constructor Function"""

        self.ip_address = ip_address
        self.port = port
        self.max_connections = max_connections
        self.data_path = data_path
        self.active_connections = active_connections
        self.connected_clients = connected_clients

    def add_client(self, client_socket):
        self.connected_clients[client_socket] = 0

    def remove_client(self, client_socket):
        self.connected_clients.pop(client_socket)
