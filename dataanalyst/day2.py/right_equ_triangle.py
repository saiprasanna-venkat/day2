# right angled triangle
n=int(input('enter a number:'))
for i in range(1,n+1):
    print('*'*i)

#backwards right angled triangle
n=int(input('enter a number:'))
for i in range(1,n+1):
    print(' '*(n-i)+'*'*i) 

# equilateral triangle
n=int(input('enter a number:'))
for i in range(1,n+1):
    print(' '*(n-i)+'* '*i)   
