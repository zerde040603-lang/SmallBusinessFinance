from finance import Transaction, calculate_totals

transactions = []

def add_transaction(transaction_type):
    try:
        amount = float(input("Соманы енгізіңіз (KZT): "))
        if amount <= 0:
            print("Сома нөлден үлкен болуы керек!")
            return
        description = input("Операция сипаттамасы: ")
        transaction = Transaction(
            transaction_type, amount, description
        )
        transactions.append(transaction)
        print("Операция сәтті қосылды!")
    except ValueError:
        print("Қате: соманы сан түрінде енгізіңіз!")


def show_transactions():
    if not transactions:
        print("Операциялар тізімі бос!")
        return
    for number, transaction in enumerate(transactions, 1):
        print(f"{number}. {transaction.display()}")


def show_balance():
    income, expense, balance = calculate_totals(transactions)

    print("\n===== ҚАРЖЫЛЫҚ ЕСЕП =====")
    print(f"Жалпы кіріс: {income:.2f} KZT")
    print(f"Жалпы шығыс: {expense:.2f} KZT")
    print("--------------------------")
    print(f"Қалдық баланс: {balance:.2f} KZT")
    print("==========================")

def search_transaction():
    keyword = input("Іздеу сөзін енгізіңіз: ").lower()
    found = False
    for transaction in transactions:
        if keyword in transaction.description.lower():
            print(transaction.display())
            found = True
    if not found:
        print("Сәйкес операция табылмады!")


def menu():
    while True:
        print("\n===== ҚАРЖЫЛЫҚ ЕСЕП ЖҮЙЕСІ =====")
        print("1. Кіріс қосу")
        print("2. Шығыс қосу")
        print("3. Операцияларды көрсету")
        print("4. Қаржылық балансты көрсету")
        print("5. Операцияны іздеу")
        print("0. Шығу")
        choice = input("Таңдауыңыз: ")

        if choice == "1":
            add_transaction("Кіріс")
        elif choice == "2":
            add_transaction("Шығыс")
        elif choice == "3":
            show_transactions()
        elif choice == "4":
            show_balance()
        elif choice == "5":
            search_transaction()
        elif choice == "0":
            print("Бағдарлама аяқталды.")
            break
        else:
            print("Қате таңдау! Қайта енгізіңіз.")


if __name__ == "__main__":
    menu()
