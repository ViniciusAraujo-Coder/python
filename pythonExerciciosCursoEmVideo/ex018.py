from math import radians, sin, cos, tan
ang = float(input('Digite o ângulo que voce deseja: '))
seno = sin(radians(ang))
print('O ângulo de {} tem o SENO de {:.2f}'.format(ang,seno))
cose = cos(radians(ang))
print('O ângulo de {} tem COSENO de {:.2f}'.format(ang, cose))
tang = tan(radians(ang))
print('O ângulo de {} tem a TANGENTE de {:.2f}'.format(ang, tang))