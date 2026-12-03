def CalculateTotal(price, quantity):

    try:

        total = price * quantity

        return total

    except:

        return 0


print(CalculateTotal(-10, 5))
