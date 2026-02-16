# This module contains functions for filtering student data.


def filter_students_by_major(student_list, major):
    #use list comprehension to create new list of matching students
    #2 is index for major, .lower() is for case-insensitive search
    return [student for student in student_list if student[2].lower() == major.lower()]
