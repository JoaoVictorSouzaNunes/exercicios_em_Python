a=dict()
a['nome']=input('Nome: ').title()
a['média']=float(input(f'Média de {a["nome"]} '))
if a['média']>=7:
    a['Sutiação']='Aprovado'
else:
    a['Situação']='Reprovado'
for k, v in a.items():
    print(f'{k} é igual a {v}')