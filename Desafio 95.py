a=dict()
lista=list()
c=list()
while True:
    print('-'*400)
    a['nome']=input('Nome do Jogador: ').title()
    n=int(input(f'Quantas partidas {a["nome"]} jogou? '))
    for i in range(1, n+1):
        m=int(input(f'Quantos gols na partida {i}? '))
        c.append(m)
    a['gols']=c[:]
    a['total']=sum(c)
    c.clear()
    lista.append(a.copy())
    while True:
        q=input('Quer continuar? [S/N] ').upper()[0]
        if q not in 'NS':
            print('ERRO!! responda com S ou N')
        else:
            break
    if q=='N':
        break
print('-='*30)
print('cod', f'{"nome":<20}', f'{"gols":<20}', f'{"total":<20}')
print('-'*50)
for c, v in enumerate(lista):
    print(f'{c:>3}', end=' ')
    for vv in v.values():
        print(f'{str(vv):<20}', end='')
        #converte a lista em string para poder formatar
    print()
while True:
    print('-'*40)
    r=int(input('mostrar dados de qual jogador? '))
    if r<len(lista):
        print(f'-- LEVANTAMENTO DO JOGADOR {lista[r]["nome"]}: ')
        for c, v in enumerate(lista[r]['gols']):
            print(f' No jogo {c+1} fez {v} gols.')
    elif r==999:
        break
    else:
        print(f'ERRO! Não existe jogador com código {r}! Tente novamente')
print('<<VOLTE SEMPRE>>')