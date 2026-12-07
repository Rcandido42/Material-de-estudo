#variaveis
produtos = ['Teclado', 'Rato', 'Monitor', 'Headset', 'Microfone']
programa = True

# definindo funções

def listar_produtos():
     for produto in produtos:
        print(f'- {produto}')

def adicionar_produto():
    produto_mais = input(f'> Qual produto deseja adicionar? \n').lower()
    produtos.append(produto_mais)
    print("Produto adicionado com sucesso!! \n")

def remover_produto():
    remover_produto = input(f'Qual produto deseja remover? \n').lower()
    encontrado = False
    for produto in produtos:
        if produto.lower() == remover_produto:
            encontrado = True
            produtos.remove(produto)
            print(f'Produto removido com sucesso! \n')
    if encontrado == False:
                 print(f'produto não encontrado \n')

def pesquisar_produto():
    encontrado = False
    pesquisa = input(f'> qual item deseja pesquisar? ').lower()
    for produto in produtos:
        if produto.lower() == pesquisa:
            encontrado = True
            print('Produto encontrado! \n')
    if encontrado == False:
        print(f'Produto não encontrado \n')



while programa:

    #interface
    print(f'=================')
    print(f'INVENTORY MANAGER')
    print(f'=================')
    print(f'1 - pesquisar produto') #pesquisar
    print(f'2 - ver todos os produtos') #ver
    print(f'3 - adicionar produto') #adicionar
    print(f'4 - remover produto') #remover
    print(f'5 - sair') #sair

    # lógica
    escolha = input(f'Escolha a opção: ')

    if escolha == '1':
        pesquisar_produto()
    if escolha == '2':
        listar_produtos()
    if escolha == '3':
        adicionar_produto()
    if escolha == '4':
        remover_produto()
    if escolha == '5':
        print(f'A sair... \n')
        programa = False
