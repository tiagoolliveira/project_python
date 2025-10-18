vetor = []


def enfileirar(valor):
    vetor.append(valor)


def desenfileirar(vetor):
    i = 0
    temp = vetor[0]
    while i < len(vetor) - 1:
        vetor[i] = vetor[i + 1]
        i += 1


    vetor[i] = None
    return temp 

enfileirar(1)
enfileirar(2)
desenfileirar(vetor)

print(vetor)