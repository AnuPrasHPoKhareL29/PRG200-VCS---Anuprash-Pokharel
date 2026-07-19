# Question 3: Ride Fare Estimator - Anuprash Pokharel

def estimate_fare(distance_km, vehicle_type, surge=1.0):
    if vehicle_type == "bike":
        rate_per_km = 20.0
    elif vehicle_type == "car":
        rate_per_km = 50.0
    else:
        rate_per_km = 30.0
    base_fare = distance_km * rate_per_km
    final_fare = base_fare * surge
    return final_fare
normal_fare = estimate_fare(12.5, "bike")
print(f"Normal Bike Fare: Rs. {normal_fare}")
peak_fare = estimate_fare(12.5, "car", surge=1.5)
print(f"Peak Hour Car Fare: Rs. {peak_fare}")