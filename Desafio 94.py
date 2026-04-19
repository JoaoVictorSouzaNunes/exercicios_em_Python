dados=dict()
pessoas=list()
s=0
while True:
    dados['nome']=input('Nome: ').title()
    while True:
        n=input('Sexo: [M/F]').upper()[0]
        if n not in 'MF':
            print('Lamento, sua resposta é incoerente. Responda com masculino (M) ou feminino (F)!')
        else:
            break
    dados['sexo']=n
    dados['idade']=int(input('Idade: '))
    s+=dados['idade']
    pessoas.append(dados.copy())
    while True:
        m=input('Quer continuar?[S/N] ').upper()[0]
        if m not in 'SN':
            print('Erro! Responda com S ou N')
        else:
            break
    if m=='N':
        break
print('-='*20)
p=len(pessoas)
print(f'- O grupo tem {p} pessoas.')
me=s/p
print(f'- A media de idade é de {me} anos.')
print(f'- As mulheres cadastradas foram: ', end=' ')
for v in pessoas:
    if v['sexo']=='F':
        print(v['nome'], end=' ')
print()
print(f'- Lista de pessoas que estão acima da média: ')
for v in pessoas:
    if v['idade']>me:
        print('')
        for k, vv in v.items():
            print(f'{k} = {vv};', end=' ')
print()
print('<<ENCERRADO>>')