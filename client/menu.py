"Displays the user menu and handles user input."

import re


def validate_string(target_string):
    if "$" in target_string or "#" in target_string or len(target_string) >= 45:
        return False
    return True


def validate_password(password):
    if len(password) <= 26:
        password_regex = r"^(?=(?:.*[a-z]){2})(?=(?:.*[A-Z]){2})(?=(?:.*\d){2})(?=(?:.*[@%]){2})[A-Za-z\d&é'()§^!\"èçà\-_|{}\[\]*µ£+=;.,?<>\\@%]{15,26}$"
        compiled_regex = re.compile(password_regex)
        verify = re.search(compiled_regex, password)
        return bool(verify)

    else:
        return True


def validate_amount(amount):
    return bool(re.fullmatch(r"\d+(?:[.,]\d{1,2})?", amount))


def menu(username, token):
    choices = {}
    choices["Register"] = "Create your account"
    choices["Login"] = "Sign in to your account"
    choices["Logout"] = "Sign out from your session"
    choices["Deposit"] = "Deposit cash"
    choices["Withdraw"] = "Withdraw cash"
    choices["Transfer"] = "Transfer chash to another user"

    for choice, action in choices.items():
        print(f"{choice}: {action} \n")

    choice = str(input("Enter choice: "))

    match choice:
        case "Register":
            username = str(input("Enter your username: "))

            if not username:
                return "panic#no username was provided"

            password = str(input("Enter your password: "))

            if not validate_string(username) or not validate_string(password):
                return "panic#username or password contains\
illegal charcater"

            if not validate_password(password):
                return "panic#password did not met security requirement\
Minimum charcater 15, 2 special charcaters, 2 numbers, 2 upper case"

            return f"{choice}#{username}${password}"

        case "Login":
            username = str(input("Enter your username: "))
            password = str(input("Enter your password: "))

            if not validate_string(username) or not validate_string(password):
                return "panic#username or password contains\
illegal charcater"

            return f"{choice}#{username}${password}"

        case "Logout":
            if token == "":
                return "panic#Not loged in"

            return f"{choice}#{token}$"
        case "Stop":
            return "stop#program stopped by user"
        case "Deposit":
            amount = str(input("Enter amount of cash: "))

            if not validate_amount(amount):
                return "panic# Enter a valid number"

            return f"Deposit#{token}*{amount}$"
        case _:
            print(f"Unknown option: {choice}")
            return f"panic#wrong option {choice}"
