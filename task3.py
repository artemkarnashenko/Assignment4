exam_results = [
    {"student_name": "Анна", "score": 91},
    {"student_name": "Богдан", "score": 58},
    {"student_name": "Вікторія", "score": 75},
    {"student_name": "Григорій", "score": 45},
    {"student_name": "Артем  Карнашенко", "score": 100}
]
passing_score = 60
print("=== Результати іспиту ===")
for student in exam_results:
    score = student["score"]
    if score >= passing_score:
        student["passed"] = True
        print(student["student_name"], "-", score, "балів → СКЛАВ(ЛА) ✅")
    else:
        student["passed"] = False
        print(student["student_name"], "-", score, "балів → НЕ СКЛАВ(ЛА) ❌")
print("\n=== Підсумкова таблиця ===")
for s in exam_results:
    print("Ім'я:", s["student_name"], "| Бал:", s["score"], "| Пройшов:", s["passed"])
passed_count = sum(1 for s in exam_results if s["passed"])
print("\nУспішно склали іспит:", passed_count, "із", len(exam_results))