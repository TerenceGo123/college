num1 = float(input(">> "))
num2 = float(input(">> "))

var = ['+', '-', '*', '/']

print('Choose operation number: ')
for op in range(len(var)):
    print(f'{op + 1} - {var[op]}')
oper = int(input(">> "))

if oper == 1:
    print(f'{num1} + {num2} = {num1 + num2}')
elif oper == 2:
    print(f'{num1} - {num2} = {num1 - num2}')
elif oper == 3:
    print(f'{num1} * {num2} = {num1 * num2}')
elif oper == 4:
    if num2 <= 0:
        print(f'Error, {num2} <= 0')
    else:
        print(f'{num1} / {num2} = {num1 / num2}')

else:
    print('Error, this operation not found!')
