#variáveis
programa = True

credenciais = [
    {'serviço' : 'steam', 'utilizador' : 'ricardo123', 'password' : 'abc123'},
    {'serviço' : 'discord', 'utilizador' : 'ricardo', 'password' : 'xyz123'}
]
#funções
def consultar_credenciais():
    for credencial in credenciais:
     print(f' {credencial} ')





#menu
while programa:
    print(f'================')
    print(f'PassWord Manager')
    print(f'================')
    print(f'1 - Adicionar credencial')
    print(f'2 - Consultar credenciais')
    print(f'3 - Pesquisar credencial')
    print(f'4 - Remover credencial')
    print(f'5 - Gerar password')
    print(f'6 - Sair')

    #logica
    escolha = input(f'Escolha uma opção: \n')

    if escolha == '1':
        print(f'Adicionar credencial\n')
    elif escolha == '2':
        consultar_credenciais()
    elif escolha == '3':
        print(f'Pesquisar credencial\n')
    elif escolha == '4':
        print(f'Remover credencial\n')
    elif escolha == '5':
        print(f'Gerar password\n')
    elif escolha == '6':
        print(f'A sair...')
        programa = False
    else:
        print(f'Erro, opção não encontrada!\n')



    