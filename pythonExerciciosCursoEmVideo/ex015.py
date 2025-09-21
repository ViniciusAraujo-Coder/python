dias = int(input('Quantos dias alugados? '))
km = float(input('Quantos Km rodados? '))
vd = dias * 60
vkm = km * 0.15
print('-'*30)
print('Valor pelos dias rodados: R${}. \nValor pelos quilômetros rodados: R${}.'.format(vd, vkm))
print('-'*30)
print('Total à pagar: R${}'. format(vd+vkm))

#Exercício Python 15: Escreva um programa que pergunte a quantidade de Km percorridos por um
#carro alugado e a quantidade de dias pelos quais ele foi alugado. Calcule o preço a pagar,
#sabendo que o carro custa R$60 por dia e R$0,15 por Km rodado.