"Client entry point. Starts the application."

from connection import start_connection


def main():
    start_connection("localhost", 5000)


if __name__ == "__main__":
    main()
