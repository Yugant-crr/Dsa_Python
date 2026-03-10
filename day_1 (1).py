# n = 'Hello, World!'
# print(type(n))

# birth_year = int(input('Enter a Birth Year: '))
# age = 2026  - birth_year
# print(f'You are {age} years old.')

# a = float(input('Enter the length of the rectangle: '))
# b = float(input('Enter the width of the rectangle: '))        
# area = a * b
# print(f'The area of the rectangle is {area}.')

# celsius = float(input('Enter the temperature in Celsius: '))
# fahrenheit = (celsius * 9/5) + 32 
# print(f'The temperature in Fahrenheit is {fahrenheit}.')

# amt = float(input('Enter the amount: ')) 
# rate = float(input('Enter the interest rate (as a percentage): '))
# time = float(input('Enter the time (in years): '))
# simple_interest = (amt * rate * time) / 100
# print(f'The simple interest is {simple_interest}.')

a = int(input('Enter the value of a: '))
b = int(input('Enter the value of b: '))
print(f'Before swapping: a = {a}, b = {b}')
temp = a
a = b
b = temp
print(f'After swapping: a = {a}, b = {b}')