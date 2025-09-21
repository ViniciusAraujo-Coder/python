print('-' * 45)
print('{}Calculadora  Índice de Massa Corporal (IMC){}'.format('\033[1;34m', '\033[m'))
print('-' * 45)

peso = float(input('Qual seu peso? (Kg): '))
altura = float(input('Qual é a sua altura? (m): '))
imc = peso / (altura ** 2)

print('O IMC dessa pessoa é {:.2f}.'.format(imc))
if imc <= 18.5:
    print('{}Essa pessoa está ABAIXO DO PESO.{}'.format('\033[1;34m', '\033[m'))
elif 18.5 <= imc < 25:
    print('{}Essa pessoa está com PESO IDEAL.{}'.format('\033[1;92m', '\033[m'))
elif 25 <= imc < 30:
    print('{}Essa pessoa está com SOBREPESO.{}'.format('\033[1;33m', '\033[m'))
elif 30 <= imc < 40:
    print('{}Essa pessoa está com OBESIDADE!{}'.format('\033[1;35m', '\033[m'))
elif imc >= 40:
    print('{}Essa pessoa está com OBESIDADE MÓRBIDA!!.{}'.format('\033[1;31m', '\033[m'))
