compras = []
resp = 'n'
while resp != 'n':
    compras.append(input('Digite um item para a lista de compras: '))
    resp = input('Deseja continuar? s(Sim)/n(Não)')
for x in compras:
    if 'frango' in compras:
        print('Há frango na lista!')
    else:
        print('Não há frango na lista')

#Objetivo: tentar fazer de cabeça o que aprendi na aula02
