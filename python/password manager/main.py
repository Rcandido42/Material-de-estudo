import json
from pathlib import Path

#variáveis
caminho = Path(__file__).parent
programa = True

with open(caminho / 'credenciais.json', 'r', encoding='utf-8') as ficheiro:
    credenciais = json.load(ficheiro)

#funções
def consultar_credenciais():
    for credencial in credenciais:
        print(f'=======================')
        print(f"Serviço: {credencial['serviço']}")
        print(f"Utilizador: {credencial['utilizador']}")
        print(f"Password: {credencial['password']}")
        print(f'=======================\n')

def guardar_credenciais():
    with open(caminho / 'credenciais.json', 'w', encoding='UTF-8') as ficheiro:
        json.dump(credenciais, ficheiro, indent=4)

def adicionar_credencial():
    serviço = input(f'Qual serviço gostaria de adicionar? \n')
    utilizador = input(f'Qual o ser utilizador? \n')
    password = input(f'Qual a password? \n')

    credencial = {
        'serviço': serviço,
        'utilizador': utilizador,
        'password': password,
        }
    credenciais.append(credencial)
    guardar_credenciais()
    print(f'credencial guardada com sucesso!')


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
        adicionar_credencial()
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



    