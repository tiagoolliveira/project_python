frase = str(input('digite uma frase:')).strip().upper()
palavra = frase.split()
junto = ''.join(palavra)   #print('Você digitou a frase {}'.format(palavra))
inverso = ''
for letra in range(len(junto) - 1, -1, -1):
    inverso = junto[letra]
if inverso == junto:
    print('temos um PALINDROMO!')
else:
    print('A frase digita não é um palíndromo!')
