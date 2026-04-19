lista=list()
a=list()
b=list()
while True:
    n1=input('Nome: ').title()
    n2=float(input('Nota 1: '))
    n3=float(input('Nota 2: '))
    a.append(n1)
    b.append(n2)
    b.append(n3)
    a.append(b[:])
    b.clear()
    lista.append(a[:])
    a.clear()
    while True:
        m=input('Quer continuar? [S/N]').upper()[0]
        if m not in 'SN':
            print('Não entendi. Tente novamente')
        else:
            break
    if m=='S':
        print('Adicione mais um aluno: (Máx.999)')
    elif m=='N':
        break
print('-='*20)
print('N°', f'{"NOME":<20}', f'{"MÉDIA":<10}')
print('_'*40)
for c, v in enumerate(lista):
    media=(v[1][0]+v[1][1])/2
    print(f'{c:<3} {v[0]:<20} {media:<10.2f}')
print('_'*40)
while True:
    x=0
    n=input('Mostrar notas de qual aluno? (999 interrompe)').title()
    if n.isalpha():
        for v in lista:
            if n==v[0]:
                print(f'Notas de {v[0]}: {v[1]}')
                x=1
        if x==0:
            print(f'O nome {n} ainda não foi registrado, por favor tente novamente')
    if n.isnumeric():
        n=int(n)
        if n>=len(lista) and n!=999:
            print(f'O aluno N° {n} ainda não foi registrado, por favor tente novamente')
        elif n==999:
            break
        elif n<len(lista):
            for c, v in enumerate(lista):
                if n==c:
                    print(f'Notas de {v[0]}: {v[1]}')