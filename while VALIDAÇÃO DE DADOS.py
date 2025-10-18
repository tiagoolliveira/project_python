from time import sleep
sexo = str(input("Informe seu sexo [M/F]")).strip().upper()[0]
while sexo not in 'MnFf':
    sexo = str(input("Dados invalidos. por favor informe seu sexo!")).strip().upper()[0]
sleep(2)
print('sexo {} registrado com sucesso'.format(sexo))