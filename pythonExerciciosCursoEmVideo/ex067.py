cont = 1
print('-'*40)
print('{}{:^40}{}'.format('\033[1;35m','Calculadora V3.0', '\033[m'))

while True:
    try:
        if cont == 1:
            print('-' * 40)
            n = int(input('Quer ver a tabuada de que valor? '))
            print('-' * 40)
            if n < 0:
                break
        if cont <= 10:
            print(f'{n:2} X {cont:2} = {n*cont:2}')
            cont = cont + 1
        else:
            cont = 1
    except ValueError:
        print('Valor inválido. Por favor, digite um número inteiro.')