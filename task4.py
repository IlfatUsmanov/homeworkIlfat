from account import BankAccount
from credit_account import CreditAccount
from saving_account import SavingAccount
from exeptions import InvalidAmountError


class ATM:
    def __init__(self, bank):
        self.bank = bank

    def show_accounts(self, client_name):
        client = self.bank.find_client(client_name)
        return client.accounts

    def _find_account(self, client_name, account_type):
        account_types = {"debit": BankAccount, "saving": SavingAccount, "credit": CreditAccount}

        if account_type not in account_types:
            raise ValueError("Некорректный тип счёта.")

        for account in self.show_accounts(client_name):
            if type(account) is account_types[account_type]:
                return account

        raise ValueError("Счёт не найден.")

    def withdraw(self, client_name, account_type, amount):
        if amount <= 0:
            raise InvalidAmountError(amount)

        account = self._find_account(client_name, account_type)
        account.withdraw(amount)

    def deposit(self, client_name, account_type, amount):
        if amount <= 0:
            raise InvalidAmountError(amount)

        account = self._find_account(client_name, account_type)
        account.deposit(amount)