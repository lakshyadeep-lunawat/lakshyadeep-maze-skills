import math
from decimal import Decimal, ROUND_HALF_UP

def round_half_up(val):
    d = Decimal(str(val))
    return int(d.quantize(Decimal('1'), rounding=ROUND_HALF_UP))

def expected(case: dict) -> int:
    units = case["units"]
    category = case["category"]
    
    if category == "commercial":
        energy = units * 9
    elif category == "domestic":
        if units <= 100:
            energy = units * 3.5
        elif units <= 200:
            energy = 100 * 3.5 + (units - 100) * 5
        else:
            energy = 100 * 3.5 + 100 * 5 + (units - 200) * 8
    else:
        raise ValueError(f"Unknown category {category}")
        
    bill = energy + 40
    if bill < 150:
        bill = 150
        
    tax = bill * Decimal('0.05') if isinstance(bill, Decimal) else bill * 0.05
    total = bill + tax
    return round_half_up(total)
