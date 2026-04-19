def leiaDinheiro(a):
    #válido=False
    #while not valido:
    while True:
        m=input(a)
        m=f'{m}'.replace(',', '.')
        n=m.replace('.', '')
        if m.strip().isalpha():
            print(f'ERRO: "{m.strip()}" é um preço inválido!')
        if m.strip()=='':
            print(f'ERRO: "" é um preço inválido!')
        if n.strip().isnumeric():
            m=float(m)
            return m
            break