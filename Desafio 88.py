from random import randint

lista=list()
a=list()
print('-='*20)
print(f'{"JOGO DA MEGASENA":^20}')
print('-'*20)
n=int(input('Quantos jogos você quer sortear? '))
print('-='*2, f'{f"SORTEANDO {n} JOGOS":^20}', '-='*2)
for i in range(0, n):
    while len(a)<6:
        m=randint(1, 60)
        if m not in a:
            a.append(m)
    lista.append(a[:])
    a.clear()
    print(f'Jogo {i+1}: {lista[i]}')
print('-='*4, f'{"<BOA SORTE>":^10}', '-='*4)

