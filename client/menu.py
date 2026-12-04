"Displays the user menu and handles user input."


def menu(username, token):
    choices = {}
    choices["Register"] = "Create your account"
    choices["Login"] = "Sign in to your account"
    choices["Logout"] = "Sign out from your session"
    choices["Deposit"] = "Deposit cash"
    choices["Withdraw"] = "Withdraw cash"

    for choice, action in choices.items():
        print(f"{choice}: {action} \n")

    choice = str(input("Enter choice: "))

    match choice:
        case "Register":
            username = str(input("Enter your username: "))
            password = str(input("Enter your password: "))
            return f"{choice}#{username}####{password}"
        case "Login":
            username = str(input("Enter your username: "))
            password = str(input("Enter your password: "))
            return f"{choice}#{username}####{password}"
        case "Logout":
            username = str(input("Enter your username: "))
            return f"{choice}#{username}:{token}"
        case _:
            print(f"Unknown option: {choice}")
