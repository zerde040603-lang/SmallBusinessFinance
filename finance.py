class Transaction:
    def __init__(self, transaction_type, amount, description):
        self.transaction_type = transaction_type
        self.amount = amount
        self.description = description

    def display(self):
        return (
            f"Түрі: {self.transaction_type}, "
            f"Сома: {self.amount:.2f} KZT, "
            f"Сипаттамасы: {self.description}"
        )


def calculate_totals(transactions):
    income = sum(t.amount for t in transactions
                 if t.transaction_type == "Кіріс")
    expense = sum(t.amount for t in transactions
                  if t.transaction_type == "Шығыс")
    balance = income - expense
    return income, expense, balance
# Жаңа функциялар dev тармағында әзірленеді.

# Updated finance module on dev branch