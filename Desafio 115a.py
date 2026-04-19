from EX115a.interface import menu, leiaInt, cabeçalho
#from EX115a.interface import * =>importa todas as funções ao inves de só uma por vez
from time import sleep

while True:
    menu(['Ver pessoas cadastradas', 'Cadastras nova Pessoa', 'Sair do Sistema'])
    n=leiaInt('Sua opção: ')
    if n==1:
        cabeçalho('Opção 1')
    elif n==2:
        cabeçalho('Opção 2')
    elif n==3:
        cabeçalho('Saindo do sistema. Até logo!')
        break
    else:
        print('ERRO! Digite uma opção valida')
    sleep(2)