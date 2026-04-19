from time import sleep

def contador(inicio, fim, passo):
    print('-='*20)
    if passo<0:
        passo=-passo
    elif passo==0:
        passo=1
    print(f'Contagem de {inicio} até {fim} de {passo} em {passo}')
    if inicio>fim:
        passo=-passo
        fim=fim-2
    for i in range(inicio, fim+1, passo):
        print(i, end='', flush=True)
        sleep(1)
        #flush=False => vai dar um buffer na contagem, mostrando todos os números no fim da contagem de uma vez.
    print('FIM!')


#Programa Principal
contador(1, 10, 1)
contador(10, 0, 2)
print('-='*20)
print('Agora é a sua vez!')
n1=int(input('Inicio: '))
n2=int(input('Fim: '))
n3=int(input('Passo: '))
contador(n1, n2, n3)