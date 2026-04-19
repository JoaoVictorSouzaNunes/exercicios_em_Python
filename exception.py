try:
    a=int(input('Numerador: '))
    b=int(input('Denominador: '))
    r=a/b
except KeyboardInterrupt:
    print('O usuário preferiu não informar os dados!')
except Exception as erro:
    print(f'O erro encontrado foi {erro.__cause__}')
else:
    print(f'O resultado é {r:.1f}')
print('Volte sempre! Muito obrigado!')