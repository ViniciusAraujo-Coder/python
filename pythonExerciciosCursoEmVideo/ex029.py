#Escreva um programa que leia a velocidade de um carro.
#Se ele ultrapassar 80Km/h, mostre uma mensagem dizendo que ele foi multado.
#A multa vai custar R$7,00 por cada Km acima do limite.

km = float(input('Qual é a velocidade atual do carro? '))

if km > 80:
    print('{}MULTADO!{} Voce excedeu o limite permitido que é 80Km/h'.format('\033[31m', '\033[m'))
    multa = (km - 80) * 7
    print('{}Você deve pagar uma multa de RS${:.2f}{}'.format('\033[33m', multa, '\033[m'))
print('Tenha um bom dia! Dirija com segurança!')

