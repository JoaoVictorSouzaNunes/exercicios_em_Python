from EX115a.interface import *
from EX115b.arquivo import *
from EX115c.arquivo2 import *
from time import sleep

x='cursoemvideo.txt'
if not ArquivoExiste(x):
    CriarArquivo(x)

while True:
    menu(['Ver pessoas cadastradas', 'Cadastrar nova Pessoa', 'Sair do Sistema'])
    n=leiaInt('Sua opção: ')
    if n==1:
        lerArquivo2(x)
    elif n==2:
        cabeçalho('NOVO CADASTRO')
        a=input('Nome: ')
        b=leiaInt('Idade: ')
        cadastrar(x, a, b)
    elif n==3:
        cabeçalho('Saindo do sistema. Até logo!')
        break
    else:
        print('ERRO! Digite uma opção valida')
    sleep(2)
