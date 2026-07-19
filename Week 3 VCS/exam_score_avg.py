# Question 4: Exam Score Averager - Anuprash Pokharel

def average_score(*marks):
    if len(marks) == 0:
        return 0.0
    total_marks = sum(marks)
    number_of_subjects = len(marks)
    average = total_marks / number_of_subjects
    return average
result_1 = average_score(85, 90, 78)
print(f"Average for 3 subjects: {result_1}")
result_2 = average_score(80, 75, 95, 88, 92)
print(f"Average for 5 subjects: {result_2}")