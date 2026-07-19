print("--- NEA Electricity Bill Estimator ---")
previous_reading = float(input("Enter the previous meter reading (kWh): "))
current_reading = float(input("Enter the current meter reading (kWh): "))
per_unit_rate = float(input("Enter the flat per-unit rate (Rs.): "))
service_charge = float(input("Enter the fixed monthly service/meter charge (Rs.): "))
units_consumed = current_reading - previous_reading
energy_cost = units_consumed * per_unit_rate
total_bill = energy_cost + service_charge
print("\n--- Estimated Bill Breakdown ---")
print(f"Total Units Consumed: {units_consumed:.2f} kWh")
print(f"Energy Cost: Rs. {energy_cost:.2f}")
print(f"Fixed Service Charge: Rs. {service_charge:.2f}")
print("---------------------------------")
print(f"Total Estimated Bill: Rs. {total_bill:.2f}")
print("---------------------------------")