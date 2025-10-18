n1 = int(input('digite a primeira nota'))
n2 = int(input('digite a segunda nota'))
n3 = int(input('digite a terceira nota'))
soma = n1 + n2 + n3
resultado = soma / 3
print('resultado entre as notas {}+{}+{} é igual a {}.'.format(n1, n2, n3, resultado))

if resultado >= 7:
    print('aprovado')
else:
    print('reprovado')