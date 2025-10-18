peso = float(input('digite seu peso!'))
altura = float(input('digite sua altura'))
imc = peso / (altura ** 2)

print('o IMC dessa pessoa {:.1f}'.format(imc))
if imc < 18.5:
    print('você esta ABAIXO do peso')
elif 18.5 <= imc > 25:
    print('PARABENS voce esta na faixa de peso ideal')
elif 25 <= imc > 30:
    print('voce esta em SOBREPESO!')
elif 30 <= imc > 40:
    print('voce esta em OBESIDADE, CUIDADO!')
elif imc >= 40:
    print('voce esta em OBESIDADE MÓRBIDA!')

