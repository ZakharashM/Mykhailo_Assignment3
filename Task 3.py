exam_results = [
{"student_name": "Анна", "score": 91},
{"student_name": "Богдан", "score": 58},
{"student_name": "Вікторія", "score": 75},
{"student_name": "Григорій", "score": 45},
{"student_name": "Адріана", "score": 67},
{"student_name": "Володимир", "score": 100},
{"student_name": "Вадим", "score": 35},
{"student_name": "Ростислав", "score": 78}
]
passing_score = 60 # Прохідний бал

for i in exam_results:
    name = i["student_name"]
    score = i["score"]
    i["passed"] = ""
    if score >= passing_score:
        i["passed"] = True
    else:
        i["passed"] = False
print(exam_results)

c=0
d=0
e=0
for i in exam_results:
    if i["passed"] == True:
        c = c + 1
for i in exam_results:
    d = d + 1
for i in exam_results:
    e = e + i["score"]
avg = e/d
print(f"Рівно {c} із {d} студентів успішно склали іспит")
print(f"Середня оцінка за іспит - {avg:.2f}")