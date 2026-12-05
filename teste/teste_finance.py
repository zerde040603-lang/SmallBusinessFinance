import unittest
from finance import Transaction, calculate_totals


class TestFinanceSystem(unittest.TestCase):

    def test_transaction_creation(self):
        transaction = Transaction("Кіріс", 50000, "Сату")
        self.assertEqual(transaction.transaction_type, "Кіріс")
        self.assertEqual(transaction.amount, 50000)
        self.assertEqual(transaction.description, "Сату")

    def test_calculate_totals(self):
        transactions = [
            Transaction("Кіріс", 100000, "Сату"),
            Transaction("Шығыс", 30000, "Жалдау ақысы"),
        ]
        income, expense, balance = calculate_totals(transactions)
        self.assertEqual(income, 100000)
        self.assertEqual(expense, 30000)
        self.assertEqual(balance, 70000)


if __name__ == "__main__":
    unittest.main()
