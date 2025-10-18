numeros = list()

while True:
    n = int(input("digite o número que deseja adicionar"))
    if n not in numeros:
        numeros.append(n)
        print("valor adicionado!")
    else:
        print("valor duplicado!")

    r = str(input("quer continuar S/N?"))
    if r in 'Nn':
        break
print(f"você digitou os valores {numeros}")