"""
CP1404Practical
Cumulative total income program (based on student's structure)
"""


def calculate_income(incomes, number_of_months):
    """Display the income report with cumulative totals."""
    print("\nIncome Report\n-------------")
    total = 0
    for month in range(1, number_of_months + 1):
        income = incomes[month - 1]
        total += income
        print_report(income, month, total)


def print_report(income, month, total):
    """Print one formatted report line."""
    print(f"Month {month:2} - Income: ${income:10.2f} Total: ${total:10.2f}")


def main():
    """Get incomes over a given number of months, then show the report."""
    incomes = []
    number_of_months = int(input("How many months? "))

    for month in range(1, number_of_months + 1):

        income = float(input(f"Enter income for month {month}: "))
        incomes.append(income)

    calculate_income(incomes, number_of_months)


if __name__ == "__main__":
    main()
