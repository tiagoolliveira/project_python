maior = 0
menor = 0
for pess in range(1, 6):
    peso = float(input("qual o peso {}º pessoa?".format(pess)))
    if pess == 1:
        maior = peso
        menor = peso

    else:
        if peso > maior:
            maior = peso
        if peso < menor:
            menor = peso 
print("o maior peso lido foi de {}KG".format(maior))
print("O menor peso lido foi de {}KG".format(menor))