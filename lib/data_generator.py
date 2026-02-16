# This module contains functions to lazily generate student data.

def student_generator(student_list, major):
    return (student for student in student_list if major.lower() == student[2].lower())
