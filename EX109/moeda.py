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