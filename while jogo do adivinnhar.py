from random import randint
compputador = randint(0, 10)
acertou = False
palpite = 0
while not acertou:
    jogador = int(input("qual é seu palpite?"))
    palpite += 1
    if compputador == jogador:
        acertou = True
    else:
        if jogador < compputador:
            print('mais... tente mais uma vez')
        elif jogador > compputador:
            print('menos... tente mais uma vez')


print("você acertou com {} tentativas, PARABÉNS!".format(palpite))
    
