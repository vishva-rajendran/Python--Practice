n=int(input('Enter a number of terms:'))
a=0
b=1
if n<=0:
    print('Please enter a positive integer.')
else:
    print('Fibonacci sequence:')
    for i in range(n):
        print(a)
        c=a+b
        a=b
        b=c
