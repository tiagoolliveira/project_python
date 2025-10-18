soma = 0    #ACUMULADOR 
cont = 0
for i in range(1, 501, 2):
    if i % 3 == 0:
        soma = soma + i
        cont = cont + 1 

print("A SOMA DE TODOS OS {} VALORES SOLICITADOS É {}".format(cont, soma))