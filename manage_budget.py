

def operation_info():
    while True:
        title= input("Enter the title: ").strip()
        if title != "":
            break

    while True:
        amount= float(input("Enter the amount: "))
        if amount > 0:
            break

    while True:
        date_days= int(input("What day of the month did you get that money?"))
        if 0 < date_days < 32:
            break

    while True:
        date_month = int(input("In which month did you receive that money?"))
        if 0 < date_month < 13:
            break

    while True:
        date_year = int(input("In which year did you receive that money?"))
        if 1800 < date_year < 2026 :
            break
    date = str(date_days) + "/" + str(date_month) + "/" + str(date_year)
    return title, [amount, date]

def income(incomes, balance):
    income_option = input("Add or show? ").lower().strip()
    if income_option == "add":
        title, _value = operation_info()
        incomes[title] = _value
        balance += _value[0]
    elif income_option == "show":
        for _title, value in incomes.items():
            print(f"From where: {_title}")
            print(f"Amount: {value[0]}")
            print(f"Date: {value[1]}")
    else:
        print("There is no option like that.")
    return incomes, balance

def outcome(outcomes, balance):
    outcome_option = input("Add or show? ").lower().strip()
    if outcome_option == "add":
        title, _value = operation_info()
        outcomes[title] = _value
        balance -= _value[0]
    elif outcome_option == "show":
        for title, value in outcomes.items():
            print(f"From where: {title}")
            print(f"Amount: {value[0]}")
            print(f"Date: {value[1]}")
    else:
        print("There is no option like that.")
    return outcomes, balance

def main():
    balance = 0
    incomes = {}
    outcomes = {}
    while True:
        option = int(input("1. Income, 2. Outcome, 3. Balance, 4. Exit: "))
        if option > 4 or option <= 0:
            print("There is no number like that.")
            continue

        if option == 1:
            incomes, balance = income(incomes, balance)
        elif option == 2:
            outcomes, balance = outcome(outcomes, balance)
        elif option == 3:
            print(f"Your balance is {balance}.")
        else:
            print("Bye and never come back.")
            break
main()