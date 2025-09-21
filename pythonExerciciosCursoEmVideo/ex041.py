from datetime import date
print('-' * 42)
print('{}Categoria do Atleta de acordo com a Idade{}'.format('\033[1;32m', '\033[m'))
print('-' * 42)

atual = date.today().year
nome = str(input('Primeiro nome do Atleta: '))
ano = int(input('Ano de Nascimento: '))
idade = atual - ano
print('-' * 42)

print('O(A) atleta {} tem {} anos'.format(nome, idade))
if idade <= 9:
    print('Classificação: MIRIM')
elif idade > 9 and idade <= 14:
    print('Classificação: INFANTIL')
elif idade > 14 and idade <= 19:
    print('Classificação: JÚNIOR')
elif idade > 19 and idade <= 25:
    print('Classificação: SÊNIOR')
elif idade > 25:
    print('Classificação: MASTER')
print('-' * 42)