cont = ('zero','um', 'dois', 'três', 'quatro',
        'cinco', 'seis', 'sete', 'oito', 'nove',
        'dez', 'onze', 'doze', 'treze', 'catorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito', 'dezenove', 'vinte')
while True:
    num = int(input("digite um numero de 0 a 20:"))
    if 0 <= num <= 20:
        print(f"você digitou o numero {cont[num]}")   
    else:
        print("tente novamente.", end='')
    
    resp = str(input("deseja continuar S/N?".upper()))
    
    resp = ' '
    while resp not in 'SN':
        resp = str(input("deseja continuar S/N?".upper()))
        if resp == 'N':
            break
    print("MUITO OBRIGADO!!")
