# Taking the user's input using the input function
num1 = int(input('Enter the first number: '))
num2 = int(input('Enter the second number: '))
op = input('Input an operator(+, -, * and /): ')

# Conditional statements
if op == '+':
    print(num1+num2)
elif op == '-':
    print(num1-num2)
elif op == '*':
    print(num1*num2)
elif op == '/':
    print(num1/num2)
else:
    print('Invalid operator')