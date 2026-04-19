from EX115a.interface import cabeçalho

def cadastrar(a, b='desconhedico', c=0):
    try:
        n=open(a, 'at')
        #at => adicionar (append) coisas dentro do arquivo de texto (txt)
    except:
        print('Houve um ERRO na abertura do arquivo!')
    else:
        try:
            n.write(f'{b}; {c}\n')
            #escrever dentro do arquivo
        except:
            print('Houve um ERRO na hora de escrever os dados!')
        else:
            print(f'Novo registro de {b} adicionado')
            n.close()

def lerArquivo2(d):
    try:
        n=open(d, 'rt')
    except:
        print('Erro ao ler o arquivo')
    else:
        cabeçalho('PESSOAS CADASTRADAS')
        for linha in n:
            dado=linha.split(';')
            dado[1]=dado[1].replace('\n', '')

        print(f'{dado[0]:<30}{dado[1]:>30} anos')
    finally:
        n.close()
