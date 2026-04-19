def notas(*n, sit=False):
    """
    --> Funções para analisar notas e situações de vários alunos
    :param n: uma ou mais notas de alunos (aceita várias)
    :param sit: valor opcional, indicando se deve ou não adicionar a situaçõa
    :return: dicionário com várias informações sobre a situação da turma
    """
    a=dict()
    a['total']=len(n)
    a['maior']=max(n)
    a['menor']=min(n)
    a['média']=sum(n)/len(n)
    if sit:
        if a['média']>=7:
            a['situação']='BOA'
        elif a['média']>=5:
            a['situação']='RAZOÁVEL'
        else:
            a['situação']='RUIM'
    return a



resp=notas(5.5, 9.5, 10, 6.5, sit=True)
print(resp)
help(notas)