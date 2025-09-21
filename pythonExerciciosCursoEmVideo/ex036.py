#Exercício Python 36: Escreva um programa para aprovar o
#empréstimo bancário para a compra de uma casa. Pergunte
#o valor da casa, o salário do comprador e em quantos anos
#ele vai pagar. A prestação mensal não pode exceder 30% do
#salário ou então o empréstimo será negado.

print('{}Programa para verificação de empréstimo bancário{}'.format('\033[1;32m', '\033[m'))
print('-'*30)

casa = float(input('Qual o valor da casa? R$'))
salario = float(input('Salário do comprador: R$'))
anos = int(input('Quantos anos de financiamento? '))
prestacao = casa / (anos * 12)
minimo = salario * (30/100)
print('-'*30)

print('{}Para pagar uma casa de R${:.2f} em {} anos a prestação será de R${:.2f}! {}'.format('\033[33m', casa, anos, prestacao, '\033[m'))
if prestacao >= minimo:
    print('{}Empréstimo NEGADO!{}'.format('\033[31m', '\033[m'))
else:
    print('{}Empréstimo pode ser CONCEDIDO!{}'.format('\033[32m', '\033[m'))