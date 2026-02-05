import json
import random
import string
from pathlib import Path


class Bank:
    database = 'data.json'
    data = []

    # Load data
    if Path(database).exists():
        with open(database) as fs:
            data = json.load(fs)

    @staticmethod
    def update():
        with open(Bank.database, 'w') as fs:
            json.dump(Bank.data, fs, indent=4)

    @classmethod
    def account_generate(cls):
        letters = random.choices(string.ascii_letters, k=3)
        numbers = random.choices(string.digits, k=3)
        special = random.choices("!@#$%^&*", k=1)

        acc = letters + numbers + special
        random.shuffle(acc)
        return "".join(acc)

    @staticmethod
    def find_user(accnumber, pin):
        return [i for i in Bank.data if i['accountNo'] == accnumber and i['pin'] == pin]

    def create_account(self, name, age, email, pin):
        if age < 18 or len(str(pin)) != 4:
            return "Invalid age or PIN"

        info = {
            "name": name,
            "age": age,
            "email": email,
            "pin": pin,
            "accountNo": Bank.account_generate(),
            "balance": 0
        }

        Bank.data.append(info)
        Bank.update()
        return info

    def deposit(self, acc, pin, amount):
        user = self.find_user(acc, pin)
        if not user:
            return "User not found"
        user[0]['balance'] += amount
        Bank.update()
        return "Deposit successful"

    def withdraw(self, acc, pin, amount):
        user = self.find_user(acc, pin)
        if not user:
            return "User not found"
        if user[0]['balance'] < amount:
            return "Insufficient balance"
        user[0]['balance'] -= amount
        Bank.update()
        return "Withdraw successful"

    def details(self, acc, pin):
        user = self.find_user(acc, pin)
        return user[0] if user else None

    def delete_account(self, acc, pin):
        user = self.find_user(acc, pin)
        if not user:
            return "User not found"
        Bank.data.remove(user[0])
        Bank.update()
        return "Account deleted"
