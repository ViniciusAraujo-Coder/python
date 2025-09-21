print('{}{:-^40}{}'.format('\033[1;35m','TABUADA V2.0', '\033[m'))

num = int(input('Digite um número para ver sua tabuada: '))
f = int(input('Digite até que número voce quer ver sua tabuada: '))

for c in range(1, f+1):
    print('{:2} X {:2} = {}'.format(num, c, num*c))
