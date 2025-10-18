num = float(input('digite um numero!'))
num2 = float(input('digite outro numero!'))

print('='*20)
if num > num2:
    print('{} é maior que {}'.format(num, num2))
elif num2 > num:
    print('{} é maior que {}'.format(num2, num))
else:
    print('os numeros são iguais:')
print('='*20)