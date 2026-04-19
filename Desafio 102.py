def fatorial(n, show=False):
    """
    --> Calcula o Fatorial de um número
    :param n: P número a ser calculado
    :param show: (opcional) Mostrar ou não a conta
    :return: O valor de Fatorial de um número n.
    """
    f=1
    for i in range(n, 0, -1):
        f*=i
        if show:
            if i==1:
                print(f'{i}=', end='')
            else:
                print(f'{i}x', end='')
    return f

print(fatorial(5, show=True))
help(fatorial)