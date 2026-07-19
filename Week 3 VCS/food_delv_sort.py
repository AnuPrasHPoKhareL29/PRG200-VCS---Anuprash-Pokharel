# Question 6: Sorting Food Delivery Orders - Anuprash Pokharel

orders = [
    ("Order_A", 45),
    ("Order_B", 15),
    ("Order_C", 30),
    ("Order_D", 20)
]
print("Original order list:")
print(orders)
orders.sort(key=lambda x: x[1])
print("\nSorted orders (most urgent / soonest first):")
print(orders)