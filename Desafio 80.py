a=list()
for i in range(0, 5):
    x=-1
    b=int(input('Digite um valor: '))
    if i==0:
        a.append(b)
        print(f'O número foi adicionado ao fim da lista!')
    else:
        for c, v in enumerate(a):
            if b>=v:
                x=c
        if x==c:
            a.append(b)
            print(f'O número foi adicionado ao fim da lista!')
        else:
            a.insert(x+1, b)
            print(f'O número foi adicionado a posição {x+1}')
print(f'Lista: {a}')