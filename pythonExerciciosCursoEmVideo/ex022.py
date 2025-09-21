nome = str(input('Digite seu nome completo: ')).strip() #retirar os espaços antes e depois
nome1 = nome.split() #para separar e quebrar as palavras
print('Seu nome em maiúsculas é {}'.format(nome.upper()))
print('Seu nome em minúsculas é {}'.format(nome.lower()))
print('Seu nome tem ao todo {} letras'.format(len(nome) - nome.count(' '))) #menos quantos espaços tem
print('Seu primeiro nome é {} e ele tem {} letras'.format(nome1[0] , len(nome1[0])))