listagem = ('Arroz', 4.99, 'Feijão', 5.99, 'Leite', 6.00, 'açucar', 2.69, 'lapis', 1.50)
print("="*20)
print("LISTA DE PREÇOS")
print("="*20)
for pos in range(0, len(listagem)):
    if pos % 2 == 0:
        print(f"{listagem[pos]:.<30}", end= ' ')

    else:
        print(f"R${listagem[pos]:.>7.2f}")
print("="*20)
