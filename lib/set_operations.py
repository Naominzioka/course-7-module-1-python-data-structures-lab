# This module contains operations related to sets.

def unique_majors(student_list):
    #2 is the index for student major
    return {student[2] for student in student_list}
