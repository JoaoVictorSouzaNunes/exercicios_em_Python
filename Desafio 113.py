def leiaInt(a):
    while True:
        try:
            m=int(input(a))
        except(ValueError, TypeError):
            print('ERRO! Digite um número válido.')
            continue
            #Retorna automaticamente para o inicio do while (laço de repetição)
        else:
            return m

def leiaFloat(a):
    while True:
        try:
            m=float(input(a))
        except(ValueError, TypeError):
            print('ERRO! Digite um número válido.')
            continue
        else:
            return m



n=leiaInt('Digite um número Inteiro: ')
m=leiaFloat('Digite um número real:')

print(f'Você acabou de digitar o inteiro {n} e o resl {m}')