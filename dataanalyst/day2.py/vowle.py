name=input('enter your name:')
for i in name:
    if i in 'aeiouAEIOU':
        print('*',end='')
    else:
        print(i,end='')
print()

name = input('enter your name: ')
for i in name.lower():
    if i in 'aeiou':
        print('vowel is present')
print()

# count of vowels in a string
name = input('enter your name: ')
count = 0
for i in name.lower():
    if i in 'aeiou':
        count += 1
print(f"count of vowels in {name} is: {count}")
