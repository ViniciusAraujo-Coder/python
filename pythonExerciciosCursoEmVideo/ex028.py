#Escreva um programa que faça o computador “pensar” em um número inteiro
#entre 0 e 5 e peça para o usuário tentar descobrir qual foi o número escolhido
#pelo computador. O programa deverá escrever na tela se o usuário venceu ou perdeu.

from random import randint
from time import sleep #faz o computador dar um "delay"
print('-=-'*20)
print('{}Vou pensar em um número entre 0 e 5. Tente advinhar...{}'.format('\033[35m', '\033[m'))
print('-=-'*20)

maq = randint(0,5) #Para a maquina aleatorizar um número
eu = int(input('Em que número eu pensei? '))
print('-=-'*20)
print('{}Procesando...{}'.format('\033[1:35m', '\033[m'))
sleep(2) #espera 3 segundos antes da proxima mensagem

if eu == maq:
    print('{}Parabéns! Você conseguiu me vencer!{}'.format('\033[1:32m', '\033[m'))
else:
    print('{}Ganhei! Eu pensei no número {} e não no {}{}!'.format('\033[1:31m', maq,eu, '\033[m'))





