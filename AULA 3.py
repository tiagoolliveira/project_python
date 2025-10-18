n1 = int(input('digite um valor'))
n2 = int(input('digite o segundo valor'))

s = n1 + n2
m = n1 * n2
d = n1 / n2
di = n1 // n2
p = n1 ** n2

print('a soma é {:>^2}, o produto é {}, divisão é {:^10}' .format(s, m, d))
print('divisão inteira {}, potencia {}' .format(di, p))