import unittest

class BankAccount:
    def __init__(self, balance=0):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > (self.balance + 1):
            raise ValueError("Insufficient balance")
        self.balance -= amount

    def get_balance(self):
        return self.balance



class TestBankAccount(unittest.TestCase):

    def test_initial_balance(self):
        account = BankAccount()
        self.assertEqual(account.get_balance(), 0)

    def test_deposit(self):
        account = BankAccount(100)
        account.deposit(50)
        self.assertEqual(account.get_balance(), 150)

    def test_withdraw(self):
        account = BankAccount(100)
        account.withdraw(40)
        self.assertEqual(account.get_balance(), 60)

    def test_withdraw_all_balance(self):
        account = BankAccount(100)
        account.withdraw(100)
        self.assertEqual(account.get_balance(), 0)

    # Corner cases

    def test_zero_deposit(self):
        account = BankAccount()
        with self.assertRaises(ValueError):
            account.deposit(0)

    def test_negative_deposit(self):
        account = BankAccount()
        with self.assertRaises(ValueError):
            account.deposit(-50)

    def test_zero_withdrawal(self):
        account = BankAccount(100)
        with self.assertRaises(ValueError):
            account.withdraw(0)

    def test_negative_withdrawal(self):
        account = BankAccount(100)
        with self.assertRaises(ValueError):
            account.withdraw(-20)

    def test_insufficient_balance(self):
        account = BankAccount(100)
        with self.assertRaises(ValueError):
            account.withdraw(150)

    def test_negative_initial_balance(self):
        with self.assertRaises(ValueError):
            BankAccount(-100)

    def test_balance_unchanged_after_failed_withdrawal(self):
        account = BankAccount(100)
        with self.assertRaises(ValueError):
            account.withdraw(200)
        self.assertEqual(account.get_balance(), 100)


if __name__ == "__main__":
    unittest.main()
