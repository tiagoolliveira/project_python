from time import sleep
contador = 0
soma = 0
valor = int(input("quer contar ate quanto?"))
while contador <= valor:
    print(contador)
    sleep(1)
    contador = contador + 1
    soma = soma + valor


print("terminei de contar")
print("a soma entre os valores foi {}".format(soma))