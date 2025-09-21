sexo = str(input('Informe seu genêro [M/F]: ')).strip().lower()
while sexo != 'f' and sexo != 'm':
        print('{}Dados inválidos'.format('\033[31m'))
        print('Por favor, digite alguma das opções validas{}'.format('\033[m'))
        sexo = str(input('Informe seu genêro [M/F]: ')).strip().lower()
print('{}Gênero "{}" definido com sucesso!{}'.format('\033[1;32m', sexo, '\033[m'))
0