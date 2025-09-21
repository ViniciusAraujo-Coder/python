produto_barato = ''
barato = ''
mais_1000 = preço = total = 0
contador = 1

print('-' * 40)
print('{:^40}'.format('LOJÃO SUPER BARATÃO'))
print('-' * 40)
while True:
    try:
        produto = str(input('Nome do Produto: ')).strip()
        preço = float(input('Preço: R$'))

        total = total + preço

        if contador == 1:
            barato = preço
            produto_barato = produto
        else:
            if preço < barato:
                barato = preço
                produto_barato = produto

        if preço > 1000:
            mais_1000 += 1

        escolha = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
        while escolha not in 'SN':
            escolha = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
        if escolha == 'N':
            break
    except ValueError:
            print('Valor inválido. Digite um número possivel.')

print('{:-^40}'.format(' FIM DO PROGRAMA '))
print(f'O total da compra foi R${total:.2f}')
print(f'Temos {mais_1000} produtos custando mais de R$1000.00')
print(f'O produto mais barato foi {produto_barato} que custa R${barato:.2f}')
