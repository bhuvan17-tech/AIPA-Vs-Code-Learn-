'''
result = []

for num in range(2000, 3201):
    if num % 7 == 0 and num % 5 == 0:
        result.append(str(num))

print(",".join(result))
'''
"""
num = (input("Enter a number: "))
smallest = min(num)
largest = max(num)

print("Smallest number is: ", smallest)
print("Largest number is: ", largest)
"""
'''
num = input("Enter a number: ").strip()
smallest = num[0]
largest = num[0]

for i in num:
    if i.isdigit():
        i = (i)
        if i < smallest:
            smallest = i
        if i > largest:
            largest = i

print(f"Smallest number is: {smallest}")
print(f"Largest number is: {largest}")
'''
'''
num = input("Enter a number: ")
smallest = int(num[0])
largest = int(num[0])

for i in num:
    i = int(i)
    i = (i)
    if i < smallest:
        smallest = i
    if i > largest:
        largest = i

print(f"Smallest number is: {smallest}")
print(f"Largest number is: {largest}")
'''
'''
# For odd and even number checker
num = int(input("Enter a number: "))
if num % 2 == 0:
    print(f"The {num} number is Even. ")
else:
    print(f"The {num} number is Odd. ")
'''
'''
# For prime or not prime number checker
num = int(input("Enter a number: "))
is_prime = True

if num < 2:
    is_prime = False
else:
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break

if is_prime:
    print(f"The {num} number is Prime. ")
else:
    print(f"The {num} number is Not Prime. ")
'''
'''
num = [1,2,3,4,5,6,7,8,9,10]
sum = sum(num)
print(f"The sum of the numbers in the list is: {sum}")
'''
'''
# For prime or not prime number checker from sir methods
class functions:
    def prime(self):
        self.num = int(input("Enter a number: "))
        count = 0
        for i in range(1, self.num + 1):
            if self.num % i == 0:
                count += 1
        # return True if count == 2 else False
        if count == 2:
            print(f"The {self.num} number is Prime. ")  
        else:
            print(f"The {self.num} number is Not Prime. ")

object = functions()
object.prime()
'''
'''
num = int(input("Enter a number: "))
count = 0
for i in range(1, num + 1):
    if num % i == 0 :
        count += 1
if count == 2:
    print(f"The {num} is prime. ")
else:
    print(f"The {num} is not prime. ")
'''
'''
# For reversed code 
num = input("Enter a number for reversed : ")
reverse = num[::-1]
print(f"The reverse number is: {reverse}")
'''
# class family:
#     def Grandfather(self):
#         self.name="1234656"
#         print(type(self.name))

# o=family()
# o.Grandfather()









# Student_Name = input("Enter student name :")
# Course_name = input("Enrer course name :")
# Tuition_fee = float(input("Enter tuition fee :"))
# num_Subjects = int(input("Enter number of subjects :"))

# lab_fee = 2500
# discount_rate = 0.10
# eligible_scholarship = (Tuition_fee > 40000) and (num_Subjects > 4 )

# Scholarship_discount = (Tuition_fee * discount_rate) if eligible_scholarship else 0  
# total_fee = Tuition_fee + lab_fee - Scholarship_discount

# print(f"Student Name: {Student_Name}")
# print(f"Course Name: {Course_name}")
# print(f"number of Subjects: {num_Subjects}")
# print(f"Tuition Fee: {Tuition_fee:.2f}")
# print(f"Lab Fee: {lab_fee:.2f}")
# print(f"Is Eligible for Scholarship: {eligible_scholarship}")
# print(f"Scholarship Discount: {Scholarship_discount:.2f}")
# print(f"Total Fee: {total_fee:.2f}")




# # STUDENT FEE CALCULATOR
# student_name = input("Enter Student Name: ")
# course_name = input("Enter Course Name: ")
# tuition_fee = float(input("Enter Tuition Fee: "))
# number_of_subjects = int(input("Enter Number of Subjects: "))

# # FIXED LAB FEE

# lab_fee = 2500

# # SCHOLARSHIP ELIGIBILITY AND DISCOUNT CALCULATION

# scholarship_discount = tuition_fee * 10 / 100

# scholarship_eligible = (tuition_fee > 40000) and (number_of_subjects > 4)

# total_fee = tuition_fee + lab_fee

# if scholarship_eligible:
#     final_fee = total_fee - scholarship_discount
# else:
#     final_fee = total_fee
#     scholarship_discount = 0

# # PRINTING STUDENT FEE DETAILS 

# print("\n==student Fee Details==)")
# print(f"Student Name       : {student_name}")
# print(f"Course Name        : {course_name}")
# print(f"Tuition Fee        : Rs. {tuition_fee:.2f}")
# print(f"Laboratory Fee     : Rs. {lab_fee:.2f}")
# print(f"Scholarship Discount: Rs. {scholarship_discount:.2f}")
# print(f"Scholarship Eligible: {scholarship_eligible}")
# print(f"Final Fee : Rs. {final_fee:.2f}")
