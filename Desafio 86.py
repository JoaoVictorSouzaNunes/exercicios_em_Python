a=[[0, 0, 0], [0, 0, 0], [0, 0, 0]]
for i in range(0, 3):
    for j in range(0, 3):
        n=int(input(f'Digite um valor para a posição [{i}, {j}'))
        a[i][j]=n
print('-='*20)
for i in a:
    for j in a:
        print(f'[{j:^5}', end='')
    print()