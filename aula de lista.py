valores = []
maior = 0
menor = 0
for c in range(0, 5):
    valores.append(int(input(f"digite o número na posição {c}º ")))
    if c == 0:
        maior = menor = valores[c]
    else:
        if c == 0:
            maior = menor = valores[c]
        else:
            if valores[c] > maior:
                maior = valores[c]
            if valores[c] < menor:
                menor = valores[c]
print('=-='*15)
print(f"você digitou os valores {valores}")
print(f"o maior valor digitado foi {maior} nas posicões ", end='')
for i, v in enumerate(valores):
    if v == maior:
        print(f"{i}...", end='')
print()
print(f"o menor valor digita foi {menor} nas posições ", end='')
for i, v in enumerate(valores):
    if v == menor:
        print(f"{i}...",end='')
print()