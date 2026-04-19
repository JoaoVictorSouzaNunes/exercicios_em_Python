from time import sleep

def maior(*n):
    print('-='*20)
    print('Analisando os valores passados...')
    maior=0
    for v in n:
        if v==n[0]:
            maior=v
        elif v>maior:
            maior=v
        print(v, end='', flush=True)
        sleep(1)
    print(f'Foram informados {len(n)} valores ao todo.')
    print(f'O maior valor informado foi {maior}.')


    #Programa Principal
    maior(2, 9, 4, 5, 7, 1)
    maior(4, 7, 0)
    maior(1, 2)
    maior(6)
    maior()