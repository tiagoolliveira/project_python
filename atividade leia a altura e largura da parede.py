larg = float(input('largura da parede'))
altura = float(input('altura da parede'))
área = larg * altura

print('sua parede tem a dimensão de {}x{} e sua área é de {}m².'. format(larg, altura, área))
tinta = área / 2
print('para pintar uma parede, voce precisará de {}l de tinta.'.format(tinta))