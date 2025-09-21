from math import hypot
co = float(input('Comprimento Cateto Oposto: '))
ca = float(input('Coomprimento Cateto Ajacente: '))
hi = hypot(co,ca)
print('A hipotenusa vai medir {:.2f}'.format(hi))