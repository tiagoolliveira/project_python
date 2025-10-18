tamanho = 20

# Inicializando os vetores
numeros = []
pares = []
impares = []

# Lendo os números e armazenando no vetor 'numeros'
for i in range(tamanho):
    numero = int(input(f"Digite o {i+1}º número inteiro: "))
    numeros.append(numero)

    # Verificando se o número é par ou ímpar e armazenando nos vetores correspondentes
    if numero % 2 == 0:
        pares.append(numero)
    else:
        impares.append(numero)

# Imprimindo os vetores
print("\nTodos os números digitados:", numeros)
print("Números pares:", pares)
print("Números ímpares:", impares)