"""
Program to calculate and display a user's bonus based on sales.
If sales are under $1,000, the user gets a 10% bonus.
If sales are $1,000 or over, the bonus is 15%.
"""

SALE_THRESHOLD = 1000
LOW_DISCOUNT_RATE = 0.10
HIGH_DISCOUNT_RATE = 0.15

"""
# Get sales amount from user
    sales = float(input("Enter sales: $"))
    
#processing while sales is non-negative
    WHILE sales >= 0:
        # Determine applicable discount rate
        IF sales < SALE_THRESHOLD:
            discount_rate = LOW_DISCOUNT_RATE
        ELSE:
            discount_rate = HIGH_DISCOUNT_RATE

        # Calculate and display the bonus
        PRINT "Bonus = $", (sales * discount_rate)

        sales = convert_to_float(input("Enter sales: $"))
"""

sales = float(input("Enter sales: $"))
while sales >= 0:
    if sales < SALE_THRESHOLD:
        discount_rate = LOW_DISCOUNT_RATE
    else:
        discount_rate = HIGH_DISCOUNT_RATE

    print("Bonus = $",sales * discount_rate, sep="")

    sales = float(input("Enter sales: $"))

