def expected(case: dict):
    bags = case.get("bags", [])
    if any(b > 35 for b in bags):
        return "REJECT"
        
    cabin = case["cabin"]
    route = case["route"]
    tier = case["tier"]
    
    # Free bags count
    free_count = 1 if cabin == "economy" else 2
    if tier == "gold":
        free_count += 1
        
    # Extra bag fee
    extra_bag_fee = 1500 if route == "domestic" else 3500
    
    # Weight limit per bag
    base_limit = 15 if cabin == "economy" else 32
    if tier in ("silver", "gold"):
        limit = min(base_limit + 7, 35)
    else:
        limit = base_limit
        
    # Overweight rate
    overweight_rate = 350 if route == "domestic" else 800
    
    total = 0
    for idx, weight in enumerate(bags):
        # Is bag paid?
        if idx >= free_count:
            total += extra_bag_fee
        # Overweight fee
        if weight > limit:
            total += (weight - limit) * overweight_rate
            
    return total
