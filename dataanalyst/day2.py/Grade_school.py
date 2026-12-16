Marks=int(input('enter the marks:'))
if Marks>100 or Marks<0:
    print('Invalid marks')
elif Marks>=90:
    print('Grade A')
elif Marks>=75:
    print('Grade B')    
elif Marks>=60:
    print('Grade C')
elif Marks>=50:
    print('Grade D')
elif Marks>=35:
    print('Grade E')
elif Marks<35:
    print('Grade F')
else:
    print('Invalid marks')