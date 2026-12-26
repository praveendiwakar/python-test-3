student_names = {'dhriti': '97', 'kumud': '78', 'tanvi': '92', 'manya': '90'}
for i in student_names:
    sum = 0
    if i > 1:
        sum = sum + i

average = sum/4
print("average of class is", average)

max = max(student_names)
print("the highest scorer : ", max)

min = min(student_names)
print("the lowest scorer : ", min)

student = input('search the student of whose marks u wanna know')
if student in student_names:
    print(student_names[student])

