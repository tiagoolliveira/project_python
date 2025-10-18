
times = ('athetico-PR', 'Bahia', 'Flamengo', 'Botafogo', 'São Paulo', 'Cruzeiro', 'Atlético-MG', 'Bragantino', 'Palmmeiras', 'Internacional', 'Fortaleza', 'Grêmio', 'Vasco da Gama', 'Criciúma', 'Juventude', 'Corinthians', 'Fluminense', '  EC Vitória', 'Atletico GO', 'Cuiabá')
print(f"Os cinco primeiros times do BRASILEIRÃO são {times[0:5]}")#particionando o numero.
print(f"Os ULTIMOS quatro colocados do BRASILEIRÃO são {times[-4:]}")
print(f"Ordem ALFABETICA dos times {sorted(times)}") #sorted coloca em ordem ALFABETICA.
print(f"O time do corinthians está {times.index('Corinthians')+1}ª posição")#INDEX ele encontra a posição.