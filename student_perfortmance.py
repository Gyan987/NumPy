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

print("shape of the marks array:", marks.shape)
print("Dimensions of the marks array:", marks.ndim)
print("Data type of the marks array:", marks.dtype)

print("Total Marks of student 1:",np.sum(marks[0]))
print("Total Marks of student 2:",np.sum(marks[1]))
print("Total Marks of student 3:",np.sum(marks[2]))
print("Total Marks of student 4:",np.sum(marks[3]))
print("Total Marks of student 5:",np.sum(marks[4]))