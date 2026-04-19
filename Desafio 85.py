lista=[[], []]
for i in range(1, 8):
    n=int(input(f'Digite o {i}° número: '))
    if n%2==0:
        lista[0].append(n)
    else:
        lista[1].append(n)
print('-='*20)
lista[0].sort()
lista[1].sort()
print(f'Valores pares: {lista[0]}')
print(f'Valores impares: {lista[1]}')