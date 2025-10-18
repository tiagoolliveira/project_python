cont = 0
while True:
    idade = int(input("idade?"))
    if idade >= 18:
        cont += 1
    sexo = ' '
    while sexo not in 'MF':
        sexo = str(input('qual seu sexo? M/F')).strip().upper()[0]
        if sexo == 'Mm':
            cont += 1
    resp = ' '
    while resp not in 'SN':
        resp = str(input("quer continuar? S/N")).strip().upper()[0]
    if resp == 'N':
         break
print('acabou')
print(f"A quantidade de pessoas maiores de 18 anos são {cont} quantidade de homens = {sexo}")

