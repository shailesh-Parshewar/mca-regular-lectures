# performing analysis with numpy

import numpy as np
students = np.array(["Sneha", "Shailesh", "Darshana", "Abhishek", "Dev"])

marks = np.array([
    [95,43,44,75,72],
    [45,35,86,98,12],
    [56,89,57,63,72],
    [18,85,36,88,12],
    [59,65,74,72,81]
])


# student-wise average

student_avg = marks.mean(axis=1)


print("student wise average : ", student_avg)

failed_students = (marks < 40).sum(axis=1)

print("student who failed ", failed_students)


# get the student name whose average is less than 50
sup = students[student_avg< 50]
print("student who need grace marks : ", sup)

total_marks = marks.sum(axis=1)

print("total marks per student : ", total_marks)


# -----------------------------------------------------------------------------------------------------
print("-"*64)
sales = np.array([
    [100,120,340,160,135],
    [141,152,153,163,210],
    [132,156,164,152,105]
])

products = np.array(["Laptop", "Mouse", "Headphones", "Mobile", "Charger"])

total_sales_per_product = sales.sum(axis=0)

print("total sales per product : ", total_sales_per_product)

total_sales = np.array(total_sales_per_product).sum()

print("total sales : ", total_sales)

print(products[np.argmax(total_sales_per_product)])

# -------------------------------------------------------------------------------------------

print("-"*64)

# this is heart rate data of multiple patients recorded across three sessions
heart_rate_data = np.array([
    [72,80,85],
    [76,72,84],
    [82,85,90]
])

print("average hear rate per patient : ", heart_rate_data.mean(axis=0))
print("highest heart rate recorded per patient : ", heart_rate_data.max(axis=0))

