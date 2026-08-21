import allure
import pytest



class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance
        self._transactions = []

    @property
    def balance(self):
        return self._balance
    @allure.title("Метод пополнения счета")
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть положительной")
        self._balance += amount
        self._transactions.append(("deposit", amount))

    @allure.title("Метод снятия счета")
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Сумма снятия должна быть положительной")
        if amount > self._balance:
            raise ValueError("Недостаточно средств")
        self._balance -= amount
        self._transactions.append(("withdraw", amount))

    @allure.title("Метод перевода денег")
    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)

    def transaction_count(self):
        return len(self._transactions)


@pytest.fixture(scope="function")
def account():
    return BankAccount("Test Owner", 1000)

@allure.title("Проверка пополнения счета")
@pytest.mark.parametrize("amount, expected_balance", [
    (100, 1100),
    (0.01, 1000.01),
    (500, 1500)
], ids=["пополнение на 100", "пополнение на 0.01", "пополнение на 500"])
def test_deposit_success(account, amount, expected_balance):
    allure.dynamic.title("пополнение счета")
    account.deposit(amount)
    assert account.balance == expected_balance
@allure.title("Проверка записи трансзакции счета")
@allure.epic("транзакция")
def test_deposit_records_transaction(account):
    allure.dynamic.title("транзакция")
    initial_count = account.transaction_count()
    account.deposit(200)
    assert account.transaction_count() == initial_count + 1
    assert account._transactions[-1] == ("deposit", 200)

@allure.title("Проверка пополнения счета на отрицательные суммы")
@pytest.mark.parametrize("invalid_amount", [0, -1, -100],
                         ids=["ноль", "минус 1", "минус 100"])
def test_deposit_invalid_amount(invalid_amount):
    acc = BankAccount("Owner")
    with pytest.raises(ValueError, match="Сумма пополнения должна быть положительной"):
        acc.deposit(invalid_amount)


def test_withdraw_success(account):
    initial_balance = account.balance
    account.withdraw(200)
    assert account.balance == initial_balance - 200
    assert account.balance == 800


def test_withdraw_records_transaction(account):
    initial_count = account.transaction_count()
    account.withdraw(300)
    assert account.transaction_count() == initial_count + 1
    assert account._transactions[-1] == ("withdraw", 300)


def test_withdraw_insufficient_funds(account):
    with pytest.raises(ValueError, match="Недостаточно средств"):
        account.withdraw(2000)

@allure.title("Снятие недопустимой суммы: {invalid_amount}")
@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("Банковский счёт")
@allure.story("Снятие средств")
@pytest.mark.parametrize("invalid_amount", [0, -1, -50],
                         ids=["ноль", "минус 1", "минус 50"])
def test_withdraw_invalid_amount(invalid_amount, account):
    with allure.step(f"Попытка снять недопустимую сумму: {invalid_amount}"):
        with pytest.raises(ValueError, match="Сумма снятия должна быть положительной"):
            account.withdraw(invalid_amount)


def test_withdraw_exact_balance():
    acc = BankAccount("Owner", 500)
    acc.withdraw(500)
    assert acc.balance == 0
    assert acc.transaction_count() == 1