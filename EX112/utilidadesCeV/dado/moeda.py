def aumentar(a, b, c=False):
    m=a*(1+b/100)
    if c:
        return moeda(m)
    else:
        return m

def diminuir(a, b, c=False):
    n=a*(1-b/100)
    if c:
        return moeda(n)
    else:
        return n

def dobro(a, c=False):
    if c:
        return moeda(a*2)
    else:
        return a*2

def metade(a, c=False):
    if c:
        return moeda(a/2)
    else:
        return a/2

def moeda(a):
    return f'R$ {a:.2f}'.replace('.', ',')

def resumo(a, b, c):
    print('-'*40)
    print(f'{"RESUMO DO VALOR":^40}')
    print('-'*40)
    print(f'{"Preço analisado:":<30}', f'{moeda(a)}')
    print(f'{"Dobro do preço:":<30}', f'{dobro(a, True)}')
    print(f'{"Metade do preço:":<30}', f'{metade(a, True)}')
    print(f'{f"{b}% de aumento:":<30}', f'{aumentar(a, b, True)}')
    print(f'{f"{c}% de redução:":<30}', f'{diminuir(a, c, True)}')
    print('-'*40)