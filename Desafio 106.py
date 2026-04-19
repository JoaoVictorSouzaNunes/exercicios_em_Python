def escreva(a, b='limpa'):
    from time import sleep

    sleep(1)
    fundo={'limpa':'\033[m', 'verde':'\033[42m', 'verde':'\033[44m', 'vermelho':'\033[41m'}
    print(f'{fundo[b]}', end='')
    print('~'*(len(a)+4))
    print(f' {a}')
    print('~'*(len(a)+4))
    print(f'{fundo["limpa"]}', end='')

def ajuda(a):
    from time import sleep

    sleep(1)
    print('\033[7m', end='')
    help(a)
    print('\033[m', end='')



#Programa Principal
while True:
    escreva('SISTEMA DE AJUDA PyHELP', 'verde')
    n=input('Função ou Biblioteca >')
    if n.upper()=='FIM':
        break
    escreva(f'Acessando o manual de comando \'{n}\'', 'azul')
    #para colocar aspas simples dentro de outra coloca uma contra barra antes: \"
    ajuda(n)
escreva('ATÉ LOGO!', 'vermelho')