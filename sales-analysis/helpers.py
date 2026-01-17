def calculate_total(quantity, price):
    return quantity * price

def format_currency(amount, currency_symbol='$'):
    return f"{currency_symbol}{amount:,.2f}"