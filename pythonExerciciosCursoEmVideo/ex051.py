p1 = int(input('Primeiro termo: '))
razao = int(input('Razão: '))
decimo = p1 + (10 - 1) * razao

for c in range (p1, decimo + razao, razao):
    print('{}'.format(c), end =' → ')
print('ACABOU')