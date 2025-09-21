from time import sleep

print('-' * 30)
print('{}{:^30}{}'.format('\033[1;34m','Programa Contagem Regressiva', '\033[m'))
print('-' * 30)

for c in range(10,-1 , -1):
    print('{:^30}'.format(f'{c:2}'))
    sleep(1)
print('{}{:^30}{}'.format('\033[1;35m','LANÇAR!!!!', '\033[m'))
