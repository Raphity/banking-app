"Server entry point. Loads configuration and starts the server."

from server import start_server


def main():
    """Server program entry point"""

    try:
        start_server("localhost", 5000, 20, "../data/")

    except KeyboardInterrupt as e:
        print("Server shutdown")
        raise e
    except Exception as exception:
        print("Something went wrong!")
        raise exception


if __name__ == "__main__":
    main()
