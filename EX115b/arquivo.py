from EX115a.interface import cabeçalho

def ArquivoExiste(a):
    try:
        n=open(a, 'rt')
        #open(a, 'rt') => abrir arquivo "a" para leitura (read) de arquivo texto (txt)
        n.close()
        #fechar arquivo
    except FileNotFoundError:
        #arquivo não encontrado
        return False
    else:
        return True

def CriarArquivo(b):
    try:
        n=open(b, 'wt+')
        #vt+ =>escrever (write) arquivo de texto (txt) e cria-lo caso não exista (+)
        n.close
    except:
        print('Houve um ERRO na criação do arquivo!')
    else:
        print(f'Arquivo {b} criado com sucesso!')

def lerArquivo(c):
    try:
        n=open(c, 'rt')
    except:
        print('Erro ao ler o arquivo')
    else:
        cabeçalho('PESSOA CADASTRADAS')
        #print(c.readlines()) => pega as linhas de um arquivo e coloca em uma lista
        print(n.read())
        #ler tudo (corretamente)
    finally:
        n.close()
