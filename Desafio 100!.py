from time import sleep
from random import randint

def sorteia(lista):
    print('Sorteando 5 valores da lista:', end='')
    for i in range(0, 5):
        n=randint(1, 10)
        print(n, end='', flush=True)
        lista.append(n)
        sleep(1)
    print('PRONTO!')
#O python "quebra" a linha de uma função para outra por padrão

def somaPar(lista):
    s=0
    for v in lista:
        if v%2==0:
            s+=v
    print(f'Somando os valores pares de {lista}, temos {s}')



#Programa Principal
números=list()
sorteia(números)
somaPar(números)