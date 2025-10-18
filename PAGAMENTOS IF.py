print('{:=^40}'.format('LOJAS 23PLAY SÃO LUIS'))
preço = float(input('digite o valor das compras!'))
print('''FORMAS DE PAGAMENTO
[ 1 ] á vista dinheiro/cheque
[ 2 ] á vista no cartão
[ 3 ] 2x no cartão 
[ 4 ] 3x ou mais no cartão''')
opçao = int(input('qual é sua opção'))
if opçao == 1:
    total = preço - (preço * 10 / 100)
    print('valor da compra {}R$ com 10% DESCONTO ficará {}R$'.format(preço, total))
    
elif opçao == 2:
    total = preço - (preço * 5 / 100) 
    print('valor de {}R$ vai custar {:.2f} no final'.format(preço, total))
elif opçao == 3:
    total = preço
    parcela = preço / 2
    print('sua compra será parcela 2x de {:.2f}R$ SEM JUROS'.format(parcela))
elif opçao == 4:
    total = preço + (preço * 20 / 100)
    totalparc = int(input('quantas parcelas?'))
    parcela = total / totalparc
    print('sua compra parcelada em {}x de {:.2f}R$ com juros'.format(totalparc, parcela))
    print('sua compra de {:.2f}R$ vai custar {:.2f}R$ no final'.format(preço, total))
else:
    total = preço
    print("OPÇÃO INVÁLIDA de pagamento. Tente novamente.")


