def ficha(nome='<desconhecido>', gols=0):
    return f'O jogador {nome} fez {gols} gol(s) no campeonato.'


print('-'*40)
n=input('Nome do Jogador: ').title()
m=input('Número de Gols: ')
#Se deixar n vazio: nome=
#Se deixar m vazio: gols=
if m.isnumeric():
    m=int(m)
else:
    m=0
if n.strip()=='':
    print(n)
    print(ficha(gols=m))
else:
    print(ficha(n, m))