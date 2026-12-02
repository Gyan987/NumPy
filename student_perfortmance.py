import numpy as np

marks = np.array([
    [78, 85, 92, 66],
    [45, 58, 62, 49],
    [90, 91, 88, 95],
    [33, 40, 51, 38],
    [67, 72, 70, 81]
])

#print("Student Marks:")
#print(marks)

#Question 1: Find the shape, dimensions, and data type of the marks array.
#print("shape of the marks array:", marks.shape)
#print("Dimensions of the marks array:", marks.ndim)
#print("Data type of the marks array:", marks.dtype)

#Finding the total marks of each student
#print("Total Marks of student 1:",np.sum(marks[0]))
#print("Total Marks of student 2:",np.sum(marks[1]))
#print("Total Marks of student 3:",np.sum(marks[2]))
#print("Total Marks of student 4:",np.sum(marks[3]))
#print("Total Marks of student 5:",np.sum(marks[4]))

totalmarks=np.sum(marks,axis=1)
print("Total marks of each student:",totalmarks)

#Average marks of each student
print("Average marks of each student:")
averagemarks=np.mean(marks,axis=1)
print("Average marks of each student:", averagemarks)

avgmarkssubject=np.mean(marks,axis=0)
print("Average marks in each Subject:", avgmarkssubject)

maxmarks=np.max(marks)
print("Max marks in the class:",maxmarks)


topperstd=np.argmax(totalmarks)
print("Topper is:",topperstd)

print("Students who passed all subjects:")
stdpassall=marks[(marks>=40).all(axis=1)]
print(stdpassall)

print("Individual marks greater than 80:")
print(marks[marks>80])

sort=np.argsort(totalmarks)[::-1]
for i in sort:
    print(f"Student {i+1}: {totalmarks[i]}")

print("Grace marks 5 for each student:")
gracedmarks=np.minimum(marks+5,100)
print(gracedmarks)