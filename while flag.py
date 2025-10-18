num = 0
soma = 0
cont = 0
while True:
    num = int(input("digite um número inteiro."))
    if num == 999:
        break
    cont += 1
    soma += num
print(f"quantidade de número {cont} a soma entre eles = {soma}")
