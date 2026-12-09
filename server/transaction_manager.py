import json
from decimal import Decimal, InvalidOperation
from authentication import authentify


def deposit(token, lock, server_instance, amount):

    if not token:
        return "panic:request rejected"

    username = token.split(":")[0]
    amount = float(amount)

    try:
        amount = Decimal(str(amount).replace(",", "."))
    except InvalidOperation:
        return "panic:invalid amount"

    if not amount.is_finite() or amount <= 0:
        return "panic:invalid amount"

    with lock:
        if not authentify(token, server_instance):
            return "panic:request rejected"

        bank_path = f"{server_instance.data_path}/bank.json"

        with open(bank_path, "r+", encoding="utf-8") as bank_file:
            bank_data = json.load(bank_file)

            for user in bank_data["users"]:
                if user["username"] == username:
                    user["balance"] = str(Decimal(str(user["balance"])) + amount)
                    break
            else:
                bank_data["users"].append(
                    {"username": username, "balance": str(amount)}
                )

            bank_file.seek(0)
            json.dump(bank_data, bank_file, indent=4)
            bank_file.truncate()

            return f"Success: Deposit {amount}€"
