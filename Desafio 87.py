a=[[0, 0, 0], [0, 0, 0], [0, 0, 0]]
s=0
c=0
maior=0
for i in range(0, 3):
    for j in range(0, 3):
        n=int(input(f'Digite um valor para a posição [{i}, {j}]: '))
        a[i][j]=n
        if n%2==0:
            s+=n
        if j==2:
            c+=n
        if i==1:
            if n>=maior:
                maior=n
print('-='*20)
for i in a:
    for j in a:
        print(f'[{j:^5}]', end='')
    print()
print('-='*20)
print(f'A soma dos valores pares é {s}')
print(f'A soma dos valores da terceira coluna é {c}')
print(f'O maior valor da segunda linha é {maior}')