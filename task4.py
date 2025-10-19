# Припустимо, це результати з попереднього завдання
processed_results = [
    {'student_name': 'Анна', 'score': 91, 'passed': True},
    {'student_name': 'Богдан', 'score': 58, 'passed': False},
    {'student_name': 'Вікторія', 'score': 75, 'passed': True},
    {'student_name': 'Григорій', 'score': 45, 'passed': False},
    {'student_name': 'Артем Карнашенко', 'score': 100, 'passed': True}
]
successful_students = []
for student in processed_results:
    if student["passed"] == True:
        successful_students.append(student)
        print(student["student_name"], "— успішно склав іспит ✅")
    else:
        print(student["student_name"], "— не склав 😔")
num_passed = len(successful_students)
print("\nКількість студентів, які склали іспит:", num_passed)
if num_passed > 0:
    total_score = 0
    for st in successful_students:
        total_score += st["score"]
    average_score = total_score/num_passed
    print("Середній бал серед тих, хто склав:", round(average_score, 2))
else:
    print("Ніхто не склав іспит, середній бал не обчислюю 😅")
if average_score >= 80:
    print("Вау! Успішна група 🔥")
elif average_score >= 60:
    print("Є потенціал 😉")
else:
    print("Треба ще трохи попрацювати 💪")