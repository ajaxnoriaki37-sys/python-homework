#Q1\
studentsmarks = []
for i in range(4):
 name1 = input("Enter student's name: ")
 mark1 = int(input("Enter student's mark: "))
 studentsmarks.append((name1, mark1))
name2 = input("Enter the new student's name: ")
mark2 = int(input("Enter the new student's mark: "))
studentsmarks.insert(2, (name2, mark2))
replace = input("Enter the new student's name to replace : ")
studentsmarks[2] = (replace, studentsmarks[2][1])
passStudent = []
for student in studentsmarks:
 if student[1] >= 50:
  passStudent.append(student)
print("Passed Student:")
for s in passStudent:
 print(f"{s[0]}: {s[1]}")

 #Q2\
 number = int(input("Enter a positive integer: "))
 sum_of_digits = 0
 while number > 0:
     digit = number % 10
     sum_of_digits += digit
     number //= 10
 print(f'sum of digits: {sum_of_digits}')

 #Q3\
 nunber = int(input("Enter a positive number: "))
 factorial = 1
 for i in range(1, number+ 1):
     factorial *= i
 print(f'factorial: {factorial}')

#Q4\
number1 = int(input("Enter the first number: "))
number2 = int(input("Enter the second number: "))
number3 = int(input("Enter the third number: "))
largest = max(number1, number2, number3)
print(f'largest number is: {largest}')

#Q5\
N = int(input("Enter a positive integer: "))
total_sum = 0
for i in range(1, N + 1):
 total_sum += i
print(f'the sum of first {N} is: {total_sum}')

#Q6\
number = int(input("Enter an integer: "))
digit_count = 0
if number == 0:
 digit_count = 1
else:
 num = abs(number)
 while num > 0:
  number //= 10
 digit_count += 1
print(f'the number of digit is: {digit_count}')

#Q8\
employee_names = []
for i in range(4):
 name = input("Enter the employee's name: ")
 employee_names.append(name)
employee_names.sort()
print("Sorted employee names:")
for name in employee_names:
 print(name)