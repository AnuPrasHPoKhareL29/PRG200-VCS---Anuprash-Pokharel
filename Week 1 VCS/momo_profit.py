print("--- Daily Momo Shop Profit Tracker ---")
cost_price_per_plate = float(input("Enter the cost price per plate (Rs.): "))
selling_price_per_plate = float(input("Enter the selling price per plate (Rs.): "))
plates_sold = int(input("Enter the total number of plates sold today: "))
total_revenue = plates_sold * selling_price_per_plate
total_cost = plates_sold * cost_price_per_plate
total_profit = total_revenue - total_cost
if total_revenue > 0:
    profit_margin = (total_profit / total_revenue) * 100
else:
    profit_margin = 0.0
print("\n--- Daily Financial Report ---")
print(f"Plates Sold:           {plates_sold}")
print(f"Total Revenue:         Rs. {total_revenue:.2f}")
print(f"Total Cost:            Rs. {total_cost:.2f}")
print("------------------------------")
print(f"Total Net Profit:      Rs. {total_profit:.2f}")
print(f"Profit Margin:         {profit_margin:.2f}%")
print("------------------------------")