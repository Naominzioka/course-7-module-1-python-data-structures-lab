from filters import filter_students_by_major
from data_processing import format_student_data, display_students
from set_operations import unique_majors
from data_generator import student_generator

# This module initializes student records.

# Define a list of students stored as tuples (ID, Name, Major)
students = [
    (10293, "Alice Henderson", "Software Development"),
    (44921, "Marcus Thorne", "Graphic Design"),
    (33850, "Elena Rodriguez", "Software Development"),
    (55214, "Julian Chen", "Cybersecurity"),
    (22098, "Sarah Jenkins", "Political Science"),
]

# results = filter_students_by_major(students, "Software Development")
#print(results)
# student1 = students[0]
#print(format_student_data(student1))
#display_students(students)
#print(unique_majors(students))
# software_dev_students = student_generator(students, "software development")
# for student in software_dev_students:
#     print(student)

student = (101, "Alice Johnson", "Computer Science")
print(format_student_data(student))
