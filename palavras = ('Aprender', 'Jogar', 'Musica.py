palavras = ('Aprender', 'Jogar', 'Musica', 'Casa',
            'Sonha', 'Banhar', 'Leite', 'Sertanejo')

for p in palavras:
    print(f"\n A palavra {p.upper()} temos: ", end='')
    for letras in p:
        if letras.lower() in 'aeiou':
            print(letras, end='')