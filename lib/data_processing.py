# This module contains functions to process student data.

def format_student_data(student):
    #0 is the index in the tuple for id, 1 is index for name, 2 is index for major
    return f"ID: {student[0]} | Name: {student[1]} | Major: {student[2]}"


def display_students(student_list):
    #loop through all students and display each student detail
    for student in student_list:
        #use the format_student_data function to display students in the format provided in the function
        print(format_student_data(student))