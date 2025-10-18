valor_saque = int(input("Digite o valor do saque: "))
resultado = calcular_notas(valor_saque)
print("Quantidade de notas necessárias: ", resultado)

def calcular_notas(saque):
    
    notas = [100, 50, 20, 10, 5, 2, 1]
    quantidade_notas = []
    i = 050




while saque > 0:
    quantidade = saque // notas[i]
    saque %= notas[i]
    quantidade_notas.append(quantidade)
    i += 1
    return quantidade_notas
