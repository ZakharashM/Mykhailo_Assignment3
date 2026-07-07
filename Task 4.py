employees = [
{"name": "Олена", "department": "Marketing", "salary":
25000},
{"name": "Ігор", "department": "IT", "salary": 55000},
{"name": "Наталія", "department": "Marketing", "salary":
28000},
{"name": "Олег", "department": "HR", "salary": 22000},
{"name": "Андрій", "department": "IT", "salary": 48000},
{"name": "Марія", "department": "IT", "salary": 52000},
]

def get_department_stats(employee_list, target_dept):
  filtered_employees = []
  for i in employee_list:
      if i["department"] == target_dept:
          filtered_employees.append(i)

  salaries = 0
  for j in filtered_employees:
      salaries = salaries + j["salary"]
  average_salary = salaries / len(filtered_employees)
  max_salary = filtered_employees[0]["salary"]
  max_earner = filtered_employees[0]["name"]
  for m in filtered_employees:
      if m["salary"] > max_salary:
          max_salary = m["salary"]
          max_earner = m["name"]
  return {
      "department": target_dept,
      "average_salary": round(average_salary, 2),
      "max_earner": max_earner,
      "count" : len(filtered_employees)
  }
print(get_department_stats(employees,"IT"))
print(get_department_stats(employees,"Marketing"))