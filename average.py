a=int(input('enter value1:'))
b=int(input('enter value2:'))
c=int(input('enter value3:'))
average=(a+b+c)/3
print(f'the average is {average}')
if average > a:
    print(f'the average is higher than {a}')
if average > b:
    print(f'the average is higher than {b}')
if average > c:
    print(f'the average is higher than {c}')
if average <= a and average <= b and average <= c:
    print('the average is not higher than any number')