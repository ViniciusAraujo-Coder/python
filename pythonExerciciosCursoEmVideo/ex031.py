#Calcule o preço da passagem, cobrando R$0,50 por Km para viagens
# de até 200Km e R$0,45 parta viagens mais longas.

km = float(input('Qual é a distância da sua viagem em Km? '))
if km <= 200:
    passagem = km*0.50
    print('Você esta prestes a começar uma viagem de {:.2f}Km.'.format(km))
    print('E o preço da sua passagem será de R${:.2f}'.format(passagem))
else:
    passagem = km * 0.45
    print('Você esta prestes a começar uma viagem de {:.2f}Km.'.format(km))
    print('E o preço da sua passagem será de R${:.2f}'.format(passagem))