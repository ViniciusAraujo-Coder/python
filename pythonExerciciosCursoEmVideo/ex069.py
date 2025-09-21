mais_18 = homens = mulheres_menos_20 = 0
while True:
    try:
        print('-' * 30)
        print('{:^30}'.format('CADASTRE UMA PESSOA'))
        print('-' * 30)
        idade = int(input('Idade: '))
        sexo = str(input('Sexo: [M/F] ')).strip().upper()[0]

        while sexo not in 'MF':
            sexo = str(input('Insira um genêro válido! [M/F] ')).strip()[0]

        if idade > 18:
            mais_18 = mais_18 + 1
        if sexo in 'M':
            homens = homens + 1
        if sexo in 'F' and idade < 20:
            mulheres_menos_20 = mulheres_menos_20 + 1

        escolha = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
        while escolha not in 'SsNn':
            escolha = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
        if escolha in 'N':
            break
    except ValueError:
        print('Valor inválido. Por favor, digite um número inteiro.')

print('\n{:-^30}'.format(' FIM DO PROGRAMA '))
print(f'Total de pessoas com mais de 18 anos: {mais_18}.')
print(f'Total de homens cadastrados: {homens}.')
print(f'Total de mulheres com menos de 20 anos cadastradas: {mulheres_menos_20}.')
