def voto(ano):
    from datetime import datetime
    #Uma importação dentro de uma def também só funciona para a função

    atual=datetime.now().year
    idade=atual-ano
    if idade<16:
        return f'Com {idade} anos: VOTO OPCIONAL.'
    else:
        return f'Com {idade} anos: VOTO OBRIGATÓRIO.'



print('-'*40)
n=int(input('Em que ano você nasceu? '))
print(voto(n))