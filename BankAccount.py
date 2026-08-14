
class BankAccount:
    bank_name = ""

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if self.is_amount_valid(amount):
            self.balance += amount
            print(f"{self.owner} пополнил счёт на {amount}. Баланс: {self.balance}")
        else:
            print("Ошибка: сумма должна быть больше 0")

    def withdraw(self, amount):
        """Снять деньги (не уходя в минус)"""
        if not self.is_amount_valid(amount):
            print("Ошибка: сумма должна быть больше 0")
            return

        if amount > self.balance:
            print("Недостаточно средств")
        else:
            self.balance -= amount
            print(f"{self.owner} снял {amount}. Баланс: {self.balance}")

    @classmethod
    def bank_info(cls):
        return f"{cls.bank_name}"

    @staticmethod
    def is_amount_valid(amount):
        return amount > 0


acc1 = BankAccount("Анна", 1000)
print(acc1.bank_info())

acc1.deposit(500)
acc1.withdraw(2000)
acc1.withdraw(700)

print(BankAccount.is_amount_valid(-50))
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        if self.is_amount_valid(amount):
            self.balance += amount
        return self.balance  # Возвращаем актуальный баланс

    def withdraw(self, amount):
        if self.is_amount_valid(amount):
            self.balance -= amount
        return self.balance  # Возвращаем актуальный баланс

    def get_balance(self):
        return self.balance

    def is_amount_valid(self, amount):
        return amount > 0


initial_balance = float(input())
deposit_amount = float(input())
withdraw_amount = float(input())

account = BankAccount(initial_balance)
print(account.get_balance())
print(account.deposit(deposit_amount))
print(account.withdraw(withdraw_amount))