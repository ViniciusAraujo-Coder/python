print('{}{:=^40}{}'.format('\033[1;35m', 'LOJAS ARAÚJO', '\033[m'))
preço = float(input('Preço das compras: R$'))
print('{}{}{}'.format('\033[1;35m', '=' * 40, '\033[m'))

print('''FORMAS DE PAGAMENTO
[ 1 ] à vista dinheiro/cheque
[ 2 ] à vista cartão
[ 3 ] 2x no cartão
[ 4 ] 3x ou mais no cartão''')
print('{}{}{}'.format('\033[1;35m', '=' * 40, '\033[m'))

opção = int(input('Qual é a opção? '))

print('{}{}{}'.format('\033[1;35m', '=' * 40, '\033[m'))


if opção == 1:
    total = preço - (preço * 10/100)
elif opção == 2:
    total = preço - (preço * 5/100)
elif opção == 3:
    total = preço
    parcela = total / 2
    print('Sua compra será parcelada em 2x de R${:.2f} SEM JUROS.'.format(parcela))
elif opção == 4:
    total = preço + (preço * 20/100)
    qntparcelas = int(input('Quantas parcelas? '))
    parcela = total / qntparcelas
    print('Sua compra será parcelada em {}x de R${:.2f}.'.format(qntparcelas, parcela))

print('Sua compra de R${:.2f} vai custar R${:.2f} no final.'.format(preço, total))