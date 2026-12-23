a=int(input('Enter first number: '))
b=int(input('Enter second number: '))
print('1. Addition')
print('2. Subtraction')
print('3. Multiplication')
print('4. Division')
choice=int(input('Enter your choice: '))
if (choice==1):
    result=a+b
    print('The sum is:',result)
elif (choice==2):
    result=a-b
    print('The difference is:',result)
elif (choice==3):
    result=a*b
    print('The product is:',result)
elif (choice==4):
    if b!=0:
        result=a/b
        print('The quotient is:',result)
    else:
        print('Error: Division by zero is not allowed.')
else:
    print('Invalid choice. Please select a valid operation.')