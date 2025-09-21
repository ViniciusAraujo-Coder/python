#Faça um programa que leia o ano de nascimento de um jovem
#e informe, de acordo com a sua idade, se ele ainda vai se
#alistar ao serviço militar, se é a hora exata de se alistar
#ou se já passou do tempo do alistamento. Seu programa também
#deverá mostrar o tempo que falta ou que passou do prazo.

print('-' * 40)
print('{}Programa de verificação de Alistamento Militar{}'.format('\033[1;32m', '\033[m'))
print('-' * 40)

from datetime import date
atual = date.today().year  # Código para achar o ano atual.

nome = str(input('Qual seu primeiro nome? ')).strip().capitalize()
nasc = int(input('Ano de nascimento: '))

print('''Qual seu gênero: 
[ 1 ] Masculino 
[ 2 ] Feminino
[ 3 ] Prefiro não dizer''')
sexo = int(input('Sua opção: '))
idade = atual - nasc

print('-' * 40)
print('Quem nasceu em {} tem {} anos em {}.'.format(nasc, idade, atual))

if sexo == 2:
    if idade == 18:
        print('{}, você pode se alistar voluntariamente neste ano!'.format(nome))
    elif idade < 18:
        saldo = 18 - idade
        print('{}, ainda faltam {} ano(s) para você poder se alistar voluntariamente!'.format(nome, saldo))
        ano = atual + saldo
        print('Você poderá se alistar voluntariamente em {}.'.format(ano))
    else:
        saldo = idade - 18
        print('{}, você já pode se alistar voluntariamente há {} ano(s)!'.format(nome, saldo))
        ano = atual - saldo
        print('Você poderia ter se alistado voluntariamente desde {}.'.format(ano))
elif sexo == 1 or 3:
    if idade == 18:
        print('{}, você deve se alistar neste ano ainda!'.format(nome))
    elif idade < 18:
        saldo = 18 - idade
        print('{}, ainda faltam {} anos para o alistamento!'.format(nome, saldo))
        ano = atual + saldo
        print('Seu alistamento será em {}.'.format(ano))
    else:
        saldo = idade - 18
        print('{}, você já deveria ter se alistado há {} ano(s)!'.format(nome, saldo))
        ano = atual - saldo
        print('Seu alistamento foi em {}.'.format(ano))
