num = cont = soma = 0
num = int(input("digitee um numero?"))
while num != 999:
    cont += 1
    soma += num
    num = int(input("digitee um numero?"))

print("a qunatidade de numeros digitados foi {} e a soma entre é = {}".format(cont, soma))