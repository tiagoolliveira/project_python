from time import sleep
n1 = int(input("digite o primeiro número:"))
n2 = int(input("digite o segundo número:"))
opção = 0
while opção != 5:
    print('''      [ 1 ] Somar
      [ 2 ] Multiplicar
      [ 3 ] Maior
      [ 4 ] Novos números
      [ 5 ] Sair do programa''')
    opção = int(input('qual é  sua opção?'))

    if opção == 1:
        soma = n1 + n2
        print('a soma entre {} + {} foi {}'.format(n1, n2, soma))

    elif opção == 2:
        produto = n1 * n2
        print("O resultado entre o produto {} x {} é {}".format(n1, n2, produto))

    elif opção == 3:
        if n1 > n2:
            maior = n1
        else:
            maior = n2
        print('entre {} e {} maior valor é {}'.format(n1, n2, maior))
    
    elif opção == 4:
        print('informe os  números novamente')
        n1 = int(input("digite o primeiro número:"))
        n2 = int(input("digite o segundo número:"))
    
    elif opção == 5:
        sleep(1)
        print("finalizando...")

    else:
        print("opção invalida! TENTE NOVAMENTE...")

print('fim do programa volte sempre!')

