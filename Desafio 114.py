def leiaInt(a):
    while True:
        m=input(a)
        if m.isnumeric():
            return int(m)
            #O return funciona como um break
        else:
            print(f'ERRO! Digite um número válido.')



n=leiaInt('Digite um número: ')
print(f'Você acabou de digitar o número {n}')