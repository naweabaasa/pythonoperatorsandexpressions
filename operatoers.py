#1.	What is the difference between = and ==?
# =assigns a value to a variable in arithmetic operators while == means equal to in comparison operators
d = 5
print("d==5")
#2.	What is the output of 10 % 3? 
# % means modulus in arithmetic operations whereby it returns the remainder after dividing the dividend by the divisor
# 10 % 3, 10 divided by 3 gives 3 remainder 1
a=10
b=3
c = a % b
print(c)

#3.	Write an example using the not operator.
# During logical operations, using not reverses the result 
a = 5
print(not(a==10))
# since == means equal to, a == 10 means false but applying not means, true will be printed


#4.	What will this print be? 
# a = 4 
# b = 2 
# print(a ** b // b)
# Under arithmetic operations, ** represents exponetion while // represents floor division; whereby the result is an interger(whole number)
# Therefore, (a ** b // b) means 4^2 giving 16 then 16/2 gives 8.000 thus the answer is 8
a = 4 
b = 2 
print(a ** b // b)


#CodingPractice

#1.	Area and Perimeter of a Rectangle 
length = 8 
width = 3 
area = length * width 
perimeter = 2 * (length + width) 
print("Area:", area) 
print("Perimeter:", perimeter) 
# Calculating the area of a rectangle requires one to multiply the length by the width thus using the multiplication operator
# Calculating the perimeter of a rectangle requires one to double the sum of length and width 
# Thus using the addition operator to get the sum of the two different sides and multiplication for doubling the sum


#2.	Check if a Number is Even 
num = int(input("Enter a number: ")) 
print(num % 2 == 0)
# To know if a number is even, it must be divisible by two leaving no reminder.
# We wil have to input a number that is an integer integer; a whole number 

#3.	Combine Logical Operators
x = 7 
y = 10 
print(x > 5 and y < 15) 
# The print expression combines the comparison(>,<) and logical(and) operators 
# During logical operators, the use of and inorder to print true means both conditions msut be true
# Therefore: x > 5; 7>5, is true: y < 15; 10 < 15,is true: hence true will be printed    

#4.	Temperature Check
temp = 30 
print(temp > 25 and temp < 35)
# The print expression combines the comparison(>,<) and logical(and) operators 
# During logical operators, the use of and inorder to print true means both conditions msut be true
# Therefore: temp > 35; 30 > 25, is true: temp < 35; 30 < 35,is true: hence true will be printed


