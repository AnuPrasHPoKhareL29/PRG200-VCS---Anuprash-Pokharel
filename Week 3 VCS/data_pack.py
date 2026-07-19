# Question 2: Mobile Data Pack Recharge - Anuprash Pokharel

def recharge_cost(gb, validity_days=30):
    if gb == 1:
        base_price = 100.0
    elif gb == 5:
        base_price = 250.0
    elif gb == 10:
        base_price = 400.0
    else:
        base_price = gb * 45.0
    total_price = base_price
    return total_price
cost_default = recharge_cost(5)
print(f"Cost for 5 GB with default 30 days: Rs. {cost_default}")
cost_custom = recharge_cost(10, validity_days=60)
print(f"Cost for 10 GB with custom 60 days: Rs. {cost_custom}")