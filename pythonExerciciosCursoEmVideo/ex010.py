real = float(input('Quanto dinheiro você tem na sua carteira? R$'))
dolar = real / 5.24 #conversão com base no dia 31/05/2024
peso = real / 0.005857 #conversão com base no dia 31/05/2024
print('Com R${:.2f} (Real Brasileiro) você pode comprar: \nUS${:.2f} (Dólar Americano) \nARS${:.2f} (Peso Argentino)'.format(real, dolar, peso))