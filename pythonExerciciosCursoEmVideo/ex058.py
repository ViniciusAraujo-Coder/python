from random import randint

# Exibe a mensagem inicial
print('{}{}{}'.format('\033[1;35m', '='*50, '\033[m'))
print('{}Acabei de pensar em um número entre 0 e 10.\nTente adivinhá-lo!!!{}'.format('\033[1;34m', '\033[m'))
print('{}{}{}'.format('\033[1;35m', '='*50, '\033[m'))

# Inicializa variáveis
palpites = 1
computador = randint(0, 10)

# Solicita o primeiro palpite do jogador
jogador = int(input('Qual é seu palpite?: '))
print('{}{}{}'.format('\033[1;35m', '='*50, '\033[m'))

# Loop até o jogador acertar o número
while jogador != computador:
    if jogador > computador:
        print('Menos... Tente mais uma vez.')
    else:
        print('Mais... Tente mais uma vez.')

    jogador = int(input('Qual é seu palpite? '))
    print('{}{}{}'.format('\033[1;35m', '='*50, '\033[m'))
    palpites += 1

# Exibe mensagem de parabéns conforme o número de tentativas
if palpites == 1:
    print('PARABÉNS!!! Você acertou de primeira!')
else:
    print('Parabéns!!! Você adivinhou!!\nForam necessárias {}{}{} tentativas para você acertar'.format('\033[31m', palpites, '\033[m'))
