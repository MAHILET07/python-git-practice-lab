def get_grade(student_grades, student_name):
    try:
        return student_grades[student_name]

    except KeyError:
        return "Student not found in the system"

student_grades = {
    "Mahilet": "A",
    "Abel": "B",
    "Sara": "A"
}

print(get_grade(student_grades, "Mahilet"))
print(get_grade(student_grades, "John"))