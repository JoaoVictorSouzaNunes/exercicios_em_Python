def leiaInt(a):
    while True:
        try:
            m=int(input(a))
        except(ValueError, TypeError):
            print('ERRO! Digite um número válido.')
            continue
        else:
            return m

def linha(b=50):
    print('-'*b)

def cabeçalho(c):
    linha()
    print(c.center(50))
    #centralizar em 50 caracteres
    linha()

def menu(lst):
    cabeçalho('MENU PRINCIPAL')
    for c, v in enumerate(lst):
        print(c+1, '-', v)
    linha()