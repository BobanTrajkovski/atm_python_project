def is_valid_pin(pin):
    return pin.isdigit() and len(pin) == 4

def is_valid_amount(amount):
    try:
        value = float(amount)
        return value > 0
    except:
        return False
