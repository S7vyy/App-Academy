students = [
    {
        'name' : "Thabo",
        'math' : 78,
        'english' : 67,
        'science' : 59
    },
    {
        'name' : "Katty",
        'math' : 80,
        'english' : 70,
        'science' : 69
    },
    {
        'name' : "Bianca",
        'math' : 40,
        'english' : 45,
        'science' : 30
    },
    {
        'name' : "Savyy",
        'math' : 70,
        'english' : 40,
        'science' : 60
    },
    {
        'name' : "Lebo",
        'math' : 49,
        'english' : 90,
        'science' : 68
    },
]

letter_grade = []
status = []
intervention = []
results = []

for student in students:
    average = round((student['math'] + student['english'] + student['science']) / 3,2)
    if average >= 80:
        letter_grade = 'A'
    elif 70 <= average < 80:
        letter_grade = 'B'
    elif 60 <= average < 70:
        letter_grade = 'C'
    elif 50 <= average < 60:
        letter_grade = 'D'
    else:
        letter_grade = 'F'
    
    if average >= 50:
        status = 'Pass'
    else:
        status = 'Fail'

    if average >= 50:
        intervention = 'Keep up the good work'
    else:
        intervention = 'Needs Intervention'

    result = {
            'name' : student['name'],
            'average' : average,
            'grade' : letter_grade,
            'status' : status
        }
    results.append(result)
results = sorted(results, key=lambda x: x['average'])
avg = 0

for school in results:
    avg += school['average']

# print(f'Class average: {avg/len(school)} \nHighest mark in class: {results[-1]['name']} - {results[-1]['average']} \nLowest marks in class: {results[0]['name']} - {results[0]['average']}')

for report in results:
    print()
    print(f'Students name: {report['name']} \nGrade Average: {report['average']}')
    print(f'Grade: {report['grade']} \nStatus: {report['status']}')

while True:
    print()
    search = input('Enter a students name: ').title()
    for report in students:
        if search in report['name']:
            print(f'Students name: {report.get('name')} \n-------------Subjects---------------')
            print(f'Mathematics: {report.get('math')} \nEnglish: {report.get('english')} \nScience: {report.get('science')}')
    if search == 'Q':
        break    


# print(f'Average of class: {avg/len(school)} \nHighest in class: {school['name']} = {max(avg)} \nLowest in class: {school['name']} = {min(avg)}')




## print(f'Learner: {student['name']} \nAverage : {average: .1f} \nGrade : {letter_grade} \nStatus : {status} \nIntervention : {intervention}') print()
# print(f'Students name: {student_name} \nStudents 1st subject mark: {first_subject}')
# print(f'Students 2nd subject mark: {second_subject} \nStudents 3rd subject mark: {third_subject}')
# print(f'Students letter grade: {letter_grade} \nStudents Pass status: {status}')
# print(f'Students performance review: {intervention}')