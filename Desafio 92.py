from datetime import datetime

a=dict()
a['nome']=input('Nome: ').title()
n=int(input('Ano de nascimento: '))
a['idade']=datetime.now().year-n
#ano atual
a['ctps']=int(input('Carteira de trabalho (0 não tem)'))
if a['ctps']!=0:
    a['contratação']=int(input('Ano de contratação: '))
    a['salário']=float(input('Salário R$ '))
    a['aposentadoria']=(35-(2024-a['contratação']))+a['idade']
print('-='*20)
print(a)
print('-='*20)
for k, v in a.items():
    print(f'{k} tem o valor de {v}')