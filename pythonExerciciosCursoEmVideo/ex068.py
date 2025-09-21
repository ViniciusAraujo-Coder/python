from random import randint
print('-=' * 30)
print('{}{:^60}{}'.format('\033[1;35m','JOGO DO PAR OU IMPAR','\033[m'))
vitórias = 0

while True:
    try:
        print('-=' * 30)
        jogador = int(input('Digite um valor: '))
        escolha = input('Par ou Ímpar [P/I] ').strip().lower()[0]
        print('-='*30)
        maq = randint(0, 10)
        total = maq + jogador
        impar_ou_par = total % 2
        print(f'Você jogou {jogador} e a máquina jogou {maq}. Total de {total} que é {"Par" if impar_ou_par == 0 else "Ímpar"}.')

        if escolha == 'p':
            if impar_ou_par == 0:
                print('Você ganhou!')
                vitórias += 1
            else:
                print('Você perdeu!')
                break
        elif escolha == 'i':
            if impar_ou_par != 0:
                print('Você ganhou!')
                vitórias += 1
            else:
                print('Você perdeu!')
                break
        else:
            print("Escolha inválida. Por favor, escolha 'P' para Par ou 'I' para Ímpar.")
    except ValueError:
        print("Valor inválido. Por favor, digite um número inteiro.")

print('-=' * 30)
if vitórias == 0:
    print('{}Você não ganhou nenhuma vez!{}'.format('\033[1;31m','\033[m' ))
else:
    print(f'Você acumulou {'\033[1;32m'}{vitórias}{'\033[m'} vitória(s)!!!')
