n1 = float(input('primeira nota do aluno.'))
n2 = float(input('sugunda nota do aluno.'))

m = (n1+n2) /2
print('a media entre {} e {}, é igual a {}'.format(n1, n2, m))

if m >=6:
    print('aprovado')
