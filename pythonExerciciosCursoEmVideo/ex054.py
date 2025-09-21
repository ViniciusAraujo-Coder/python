from datetime import date

atual = date.today().year
maior = 0
menor = 0

for c in range(1, 8):
   ano = int(input('Em que ano a {}º pessoa nasceu? '.format(c)))
   idade = atual - ano

   print('A {}ª pessoa tem {} anos.'.format(c, idade))  # Esta linha mostra a idade de cada pessoa
   if idade >= 18:
      maior = maior + 1
   else:
      menor = menor + 1

print('\nSendo assim, temos as seguintes informações: ')
print('{} pessoas já são MAIORES de idade.'.format(maior))
print('E {} ainda são MENORES de idade.'.format(menor))