import json
import threading
import pytest
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from account import create_account


@pytest.fixture
def account_environment(tmp_path):
    """Create a temporary accounts.json for each test."""

    data_path = tmp_path
    initial_data = {"users": [{"username": "bob", "hash": "existing_hash"}]}
    accounts_file = data_path / "accounts.json"
    with open(accounts_file, "w", encoding="utf-8") as f:
        json.dump(initial_data, f)

    lock = threading.Lock()

    return data_path, lock, accounts_file


def read_accounts(accounts_file):
    with open(accounts_file, "r", encoding="utf-8") as f:
        return json.load(f)


def test_create_account_success(account_environment):
    data_path, lock, accounts_file = account_environment
    result = create_account("alice", "my_password", lock, data_path)
    assert result is None
    users = read_accounts(accounts_file)["users"]
    assert len(users) == 2
    assert users[1]["username"] == "alice"


def test_password_is_hashed(account_environment):
    data_path, lock, accounts_file = account_environment
    password = "my_password"
    create_account("alice", password, lock, data_path)
    users = read_accounts(accounts_file)["users"]
    alice = next(user for user in users if user["username"] == "alice")
    assert alice["hash"] != password
    # Verify that the hash actually corresponds to the password.
    hasher = PasswordHasher()
    assert hasher.verify(alice["hash"], password)


def test_username_already_exists(account_environment):
    data_path, lock, accounts_file = account_environment

    result = create_account("bob", "another_password", lock, data_path)

    assert result == 1

    users = read_accounts(accounts_file)["users"]

    assert len(users) == 1
    assert users[0]["username"] == "bob"


def test_password_hashes_are_unique(account_environment):
    data_path, lock, accounts_file = account_environment

    create_account("alice", "same_password", lock, data_path)
    create_account("charlie", "same_password", lock, data_path)

    users = read_accounts(accounts_file)["users"]

    alice = next(u for u in users if u["username"] == "alice")
    charlie = next(u for u in users if u["username"] == "charlie")

    assert alice["hash"] != charlie["hash"]


def test_existing_accounts_are_preserved(account_environment):
    data_path, lock, accounts_file = account_environment

    original_users = read_accounts(accounts_file)["users"]

    create_account("alice", "password123", lock, data_path)

    users = read_accounts(accounts_file)["users"]

    assert users[0] == original_users[0]


def test_concurrent_account_creation(account_environment):
    data_path, lock, accounts_file = account_environment
    results = []

    def create():
        result = create_account("alice", "password123", lock, data_path)
        results.append(result)

    threads = [threading.Thread(target=create) for _ in range(5)]

    for thread in threads:
        thread.start()

    for thread in threads:
        thread.join()

    assert results.count(None) == 1
    assert results.count(1) == 4
    users = read_accounts(accounts_file)["users"]
    assert sum(user["username"] == "alice" for user in users) == 1
