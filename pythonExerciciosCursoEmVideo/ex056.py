#Desenvolva um programa que leia o nome, idade e sexo de 4
#pessoas. No final do programa, mostre: a média de idade do
#grupo, qual é o nome do homem mais velho e quantas mulheres
#têm menos de 20 anos.

média_idades = 0 #Média das idades.
homem_mais_velho = 0 #Idade do homem mais velho.
mulheres_vinte = 0 #Quantidade de mulheres com menos de 20 anos.
nome_mais_velho = '' #Nome do homem mais velho.

for n in range(1,5):
    print('---- {}º Pessoa ----'.format(n))
    nome = str(input('Nome: ')).strip().capitalize()
    idade = int(input('Idade: '))
    sexo = str(input('Sexo[M/F]: ')).strip().lower()

    média_idades = média_idades + idade

    if sexo == 'm':
        if homem_mais_velho == 0 or idade > homem_mais_velho:
            homem_mais_velho = idade
            nome_mais_velho = nome

    if idade < 20 and sexo == 'f':
        mulheres_vinte = mulheres_vinte + 1

média = média_idades / 4

print('-' * 40)
print('A média de idade do grupo é {:.1f}.'.format(média))
if homem_mais_velho > 0:
    print('O homem mais velho tem {} anos e se chama {}.'.format(homem_mais_velho, nome_mais_velho))
else:
    print('Não há homens no grupo.')
print('Ao todo são {} mulheres com menos de 20 anos.'.format(mulheres_vinte))
