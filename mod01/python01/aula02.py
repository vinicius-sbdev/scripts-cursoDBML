compras = []
resp = 's';
while resp != 'n':
    compras.append(input('Digite um item para sua lista de compras: '))
    resp = input('Deseja continuar? (s para Sim/n para Não) ')
for i in compras:
    if 'frango' in compras:
        print('A lista possui frango!')
    else:
        print('A lista não possui frango!')
    print(i)
