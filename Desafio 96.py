def área(a, b):
    p=a*b
    print(f'A área de um terreno {a}x{b} é de {p} m².')


#Programa principal
print('Controle de Terrenos')
print('-'*20)
n=float(input('LARGURA (m): '))
m=float(input('COMPRIMENTO (m): '))
área(n, m)