horatrabalhada = float(input('quantidade de hora trabalhada?'))
vlrhora = float(input('valor da hora de trabalho?'))
porcentdesconto = float(input('valor da porcentagem do desconto'))

salarioBruto = horatrabalhada * vlrhora
totaldesconto = (porcentdesconto / 100) * salarioBruto
salarioLiquido = salarioBruto - totaldesconto

print('salario Bruto é %8.2f' % salarioBruto)
print('desconto %8.2f' % totaldesconto)
print('salario liquido %8.2f' % salarioLiquido)
