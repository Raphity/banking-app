# Banking App — Project Structure

A small client-server banking application built with Python. Clients connect to the server over TCP sockets. The server handles authentication, account operations, transactions, and persistent storage. Multiple clients are handled concurrently using threads.

## Directory layout

```text
banking_app/
│
├── server/
│   ├── main.py
│   ├── server.py
│   ├── client_handler.py
│   ├── authentication.py
│   ├── account_manager.py
│   ├── transaction_manager.py
│   ├── storage.py
│   └── config.py
│
├── client/
│   ├── main.py
│   ├── connection.py
│   ├── authentication.py
│   └── menu.py
│
├── data/
│   ├── users.json
│   ├── accounts.json
│   └── transactions.json
│
├── logs/
│   └── banking.log
│
├── tests/
│   ├── test_authentication.py
│   ├── test_accounts.py
│   ├── test_transactions.py
│   └── test_storage.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Server files

| File | Responsibility |
| --- | --- |
| `main.py` | Server entry point. Loads configuration and starts the server. |
| `server.py` | Creates the TCP socket, binds to the configured IP address and port, listens for connections, and accepts clients. |
| `client_handler.py` | Handles an individual client connection. Receives and interprets requests, dispatches operations, and sends responses. Each connected client is handled in its own thread. |
| `authentication.py` | Registers users, verifies login credentials, hashes passwords, and manages authentication checks. |
| `account_manager.py` | Creates accounts, retrieves account information, and manages account-related operations. |
| `transaction_manager.py` | Handles deposits, withdrawals, balance checks, and transfers. Validates transactions before applying them. |
| `storage.py` | Loads and saves users, accounts, and transaction records. Centralizes file access and synchronization. |
| `config.py` | Stores configuration such as server IP address, port, maximum connections, and data-file paths. |

## Client files

| File | Responsibility |
| --- | --- |
| `main.py` | Client entry point. Starts the client application. |
| `connection.py` | Opens and closes the TCP connection, sends requests, and receives server responses. |
| `authentication.py` | Provides the client-side registration and login interactions. Sends credentials to the server and displays the result. |
| `menu.py` | Displays the user menu, collects user input, and invokes the appropriate client operations. |

## Data files

| File | Stored information |
| --- | --- |
| `users.json` | User identifiers, usernames, and password hashes. Never store plaintext passwords. |
| `accounts.json` | Account identifiers, owner identifiers, and account balances. |
| `transactions.json` | Transaction identifiers, account identifiers, transaction types, amounts, and timestamps. |

The `data/` directory contains server-managed data. The client must never read or modify these files directly.

## Other files and directories

| Path | Responsibility |
| --- | --- |
| `logs/banking.log` | Application log output, such as server events, connection activity, and errors. Avoid logging passwords or other sensitive data. |
| `tests/` | Automated tests for authentication, account operations, transactions, and storage. |
| `requirements.txt` | Third-party Python dependencies, if any. |
| `README.md` | Project overview, setup instructions, usage, and protocol documentation. |
| `.gitignore` | Excludes generated files, logs, local configuration, virtual environments, and sensitive data from version control. |

## Typical request flow

Example: a client requests a withdrawal.

1. `server.py` accepts the TCP connection.
2. The server starts a client-handling thread using `client_handler.py`.
3. `client_handler.py` receives and validates the request format.
4. The server checks that the client is authenticated.
5. `transaction_manager.py` validates the withdrawal and available balance.
6. `storage.py` safely persists the updated account balance and transaction record.
7. `client_handler.py` sends the result to the client.

## Concurrency considerations

- Give each connected client its own thread.
- Shared account and transaction data must be protected against concurrent access.
- Use locks around critical operations, especially withdrawals, deposits, transfers, and file updates.
- Treat a transfer as one atomic operation: debit and credit must either both succeed or neither be applied.
- Ensure file writes cannot overlap and corrupt JSON data.
- Consider limiting the number of simultaneous client connections.

## Communication protocol

Use TCP for transport and JSON for message formatting. TCP is a byte stream, so define message boundaries. A simple option for this exercise is newline-delimited JSON: each message is one JSON object followed by a newline.

Document the request and response formats in `README.md`. Validate all messages received from clients; never trust client-provided account identifiers, balances, or authentication claims.

## Suggested development order

1. **TCP communication:** build a basic server and client that exchange messages.
2. **Multithreading:** handle several clients concurrently and manage disconnections.
3. **Authentication:** implement registration, password hashing, and login.
4. **Accounts:** implement account creation and balance retrieval.
5. **Transactions:** implement deposits and withdrawals; optionally add transfers.
6. **Persistence:** load data at startup and save changes safely.
7. **Concurrency and validation:** test simultaneous operations, malformed requests, and race conditions.
8. **Testing:** test authentication failures, overdrafts, concurrent withdrawals, and server restarts.

## Design notes

- Use `decimal.Decimal` for monetary values rather than binary floating-point numbers.
- Use a password-hashing algorithm such as Argon2id or bcrypt; do not store plaintext passwords.
- JSON files are suitable for an initial learning exercise, but they do not provide database transactions. A later extension could replace JSON storage with SQLite.
- This is an educational project structure, not a production-ready banking system.
