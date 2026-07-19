# Question 5: Student Enrollment Profile - Anuprash Pokharel

def build_profile(name, **details):
    print(f"--- Enrollment Profile for {name} ---")
    for key, value in details.items():
        print(f"{key}: {value}")
    print()
build_profile("Anuprash", program="Artificial Intelligence", portfolio="github.com/anuprash")
build_profile("Prashanna", program="Data Science", semester=1, shift="Morning")