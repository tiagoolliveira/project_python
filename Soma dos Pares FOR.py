cont = 0
soma = 0
for c in range(1, 7):
    num = (int(input("digite um {} numero.".format(c))))
    if num % 2 == 0:
        soma += num
        cont += 1
print("Você informou {} números PARES e a soma foi {}".format(cont, soma))
    

    


