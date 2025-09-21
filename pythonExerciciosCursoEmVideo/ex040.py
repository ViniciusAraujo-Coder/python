print('-'*35)
print('{}Calculadora de Média dos Alunos{}'.format('\033[1;32m', '\033[m'))
print('-'*35)

nome = str(input('Digite o nome do Aluno: '))
n1 = float(input('Primeira Nota: '))
n2 = float(input('Segunda Nota: '))
n3 = float(input('Terceira Nota: '))
média = (n1 + n2 + n3) / 3
print('-'*35)
print("Tendo as notas '{:.2f}', '{:.2f}' e '{:.2f}'. ".format(n1, n2, n3))

if média < 5:
    print('''A média do aluno {}, é {:.2f}.
Portanto, o mesmo esta {}REPROVADO{}.'''.format(nome, média, '\033[1;31m', '\033[m'))

elif média >= 5 and média <= 6.9:
    print('''A média do aluno {}, é {:.2f}.
Portanto, o mesmo esta em {}RECUPERAÇÃO.{}'''.format(nome, média, '\033[1;33m', '\033[m'))

elif média >= 7:
    print('''A média do aluno {}, é {:.2f}.
Portanto, o mesmo esta {}APROVADO.{}'''.format(nome, média, '\033[1;92m', '\033[m'))

