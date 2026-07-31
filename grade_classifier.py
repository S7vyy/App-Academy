student_name = input('Enter your name: ').title()
first_subject = float(input('Enter your 1st subjects mark: '))
second_subject = float(input('Enter your 2nd subjects mark: '))
third_subject = float(input(f'Enter your 3rd subjects mark: '))
letter_grade = ''
status = ''
intervention = ''

average_mark = (first_subject + second_subject + third_subject) / 3

if average_mark >= 80:
    letter_grade = 'A'
elif 70 <= average_mark < 80:
    letter_grade = 'B'
elif 60 <= average_mark < 70:
    letter_grade = 'C'
elif 50 <= average_mark < 60:
    letter_grade = 'D'
else:
    letter_grade = 'F'
    intervention = 'Needs Intervention'
    

if average_mark >= 50:
    status = 'Pass'
else:
    status = 'Fail'

if average_mark >= 50:
    intervention = 'Keep up the good work'
else:
    intervention = 'Needs Intervention'

print()
print(f'Students name: {student_name} \nStudents 1st subject mark: {first_subject}')
print(f'Students 2nd subject mark: {second_subject} \nStudents 3rd subject mark: {third_subject}')
print(f'Students letter grade: {letter_grade} \nStudents Pass status: {status}')
print(f'Students performance review: {intervention}')