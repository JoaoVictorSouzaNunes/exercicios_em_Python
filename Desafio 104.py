def leiaInt(a):
    while True:
        m=input('Digite um número: ')
        if m.isnumeric():
            return int(m)
            #O return funciona como um break
        else:
            print('ERRO! Digite um número válido.')



n=leiaInt('Digite um número')
print(f'Você acabou de digitar um número {n}')