def get_retail_purchase():
    """ Get the details of the retail purchase"""
    desc = input("Enter retail item description: ")
    quantity = int(input("Enter quantity purchased: "))
    unit_price = float(input("Enter price per unit: "))
    tax = float(input("Enter tax: "))

    return desc, quantity, unit_price, tax


def calculate_subtotal(unit_price, quantity_sold):
    """Calculates the total before taxes
        :param: unit_price: The item price
        :param: quantity_sold: Number of items in the order
        :return: the tax amount"""
    return unit_price * quantity_sold


def calculate_tax(subtotal, tax_rate):
    """ Calculates the tax amount
        :param: subtotal: Total before tax
        :param: tax_rate: Decimal tax
        :return: The tax amount"""
    return subtotal * tax_rate


def calculate_total(subtotal, tax_amount):
    """Calculate the total with tax
        :param: subtotal: Total before tax
        :param: tax_amount: The total taxes
        :return: Total with tax"""
    return subtotal + tax_amount


def display_sales_receipt(desc, quantity, unit_price,
                          tax_rate, subtotal, tax_amount, total):
    """Display Sales Information"""
    print('Sales Receipt: ')
    print('Item Description:', desc)
    print('Number of Items:', quantity)
    print('Unit Price:', unit_price)
    print('Tax Rate:', tax_rate)
    print('Subtotal:', subtotal)
    print('Tax:', tax_amount)
    print('Total:', total)


def main():
    desc, quantity, unit_price, tax = get_retail_purchase()
    subtotal = calculate_subtotal(unit_price, quantity)
    tax_amount = calculate_tax(subtotal, tax)
    total = calculate_total(subtotal, tax_amount)
    display_sales_receipt(desc, quantity, unit_price, tax, subtotal, tax_amount, total)


if __name__ == "__main__":
    main()
