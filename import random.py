from random import randint
from time import sleep
computador = randint(0, 5) #faz o computador "pensar"
print('-=-' * 20)
print('vou pensar em um numero de 0 a 5, tente adivinhar...')
print('-=-' * 20)
jogador = int(input('em que número eu pensei?')) #jogador tenta adivinhar
print("BORA")
sleep(1)
print('JO')
sleep(1)
print('GAR')

if jogador == computador:
    print('PARABENS! você conseguiu me vencer!')
else:
    print('GANHEI! eu pensei no número {} e não no {}'.format(computador, jogador))