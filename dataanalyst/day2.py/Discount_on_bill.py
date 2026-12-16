Bill_amount = int(input('enter the bill amount:'))

if Bill_amount > 5000:
    print('discount is 10%')
    discount = Bill_amount * 10 / 100
    print('discount amount:', discount)
    print('final bill amount:', Bill_amount - discount)
elif Bill_amount > 1000:
    print('discount is 5%')
    discount = Bill_amount * 5 / 100
    print('discount amount:', discount)
    print('final bill amount:', Bill_amount - discount)
else:
    print('no discount')

