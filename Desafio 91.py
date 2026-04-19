from random import randint
from time import sleep
from operator import itemgetter

a=dict()
print('Valores sorteados')
for i in range(1, 5):
    a[f'jogador{i}']=randint(1, 6)
for k, v in a.items():
    print(f'O {k} tirou {v}')
    sleep(1)
print('ranking dos jogadores')
b=sorted(a.items(), key=itemgetter(1), reverse=True)
#itemgetter(1)-->ordem dos valores
#itemgetter(0)-->ordem das chaves
#b é uma lista com tuplas
for c, v in enumerate(b):
    print(f'{c+1}° lugar: {v[0]} com {v[1]}')
    sleep(1)