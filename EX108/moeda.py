def aumentar(a, b):
    m=a*(1+b/100)
    return m

def diminuir(a, b):
    n=a*(1-b/100)
    return n

def dobro(a):
    return a*2

def metade(a):
    return a/2

def moeda(a):
    return f'R$ {a:.2f}'.replace('.', ',')
    #O metodo replace só funciona por causa da formatação, não funcionaria colocar o replace() pois o a é um float