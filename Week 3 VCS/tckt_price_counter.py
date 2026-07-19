# Question 1: Movie Ticket Price Calculator - Anuprash Pokharel

def ticket_price(seat_type, count):
    if seat_type == "regular":
        price_per_ticket = 300.0
    elif seat_type == "recliner":
        price_per_ticket = 450.0
    else:
        price_per_ticket = 0.0
    total_cost = price_per_ticket * count
    return total_cost
total_bill = ticket_price("regular", 3)
print(f"Total cost for 3 regular tickets: Rs. {total_bill}")
total_bill_2 = ticket_price("recliner", 2)
print(f"Total cost for 2 recliner tickets: Rs. {total_bill_2}")