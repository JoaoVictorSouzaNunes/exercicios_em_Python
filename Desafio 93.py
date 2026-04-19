a=dict()
b=list()
a['nome']=input('Nome do Jogador: ').title()
n=int(input(f'Quantas partidas {a["nome"]} jogou? '))
for i in range(1, n+1):
    m=int(input(f'Quantos gols na partida {i}'))
    b.append(m)
a['gols']=b[:]
b['total']=sum(b)
#A função sum() soma os valores da lista
b.clear()
print('-='*20)
print(a)
print('-='*20)
for k, v in a.items():
    print(f'O campo {k} tem o valor {v}.')
print('-='*20)
print(f'O jogador {a["nome"]} jogou {n} partidas')
for c, v in enumerate(a['gols']):
    print(f' => Na partida {c+1}, fez {v} gols.')
print(f'Foi um total de {a["total"]} gols.')