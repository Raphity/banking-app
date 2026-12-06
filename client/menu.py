"Displays the user menu and handles user input."


def validate_string(target_string):
    if "$" in target_string or "#" in target_string or len(target_string) >= 45:
        return False
    return True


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

            if not validate_string(username) or not validate_string(password):
                return "panic#username or password cannot contains \
                illegal charcater"

            return f"{choice}#{username}${password}"

        case "Login":
            username = str(input("Enter your username: "))
            password = str(input("Enter your password: "))

            if not validate_string(username) or not validate_string(password):
                return "panic#username or password cannot contains \
                illegal charcater"

            return f"{choice}#{username}${password}"

        case "Logout":
            if token == "":
                return "panic#Not loged in"

            return f"{choice}#{token}$"
        case "Stop":
            return "stop#program stopped by user"
        case _:
            print(f"Unknown option: {choice}")
            return f"panic#wrong option {choice}"
