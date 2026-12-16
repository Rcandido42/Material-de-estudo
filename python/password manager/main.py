import json
import secrets
import string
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
    utilizador = input(f'Qual o seu utilizador? \n')
    password = input(f'Qual a password? \n')

    credencial = {
        'serviço': serviço,
        'utilizador': utilizador, 
        'password': password,
        }
    credenciais.append(credencial)
    guardar_credenciais()
    print(f'Credencial guardada com sucesso!')

def pesquisar_credencial():
    encontrado = False
    pesquisa = input(f'Qual serviço deseja? \n')

    for credencial in credenciais:
        if pesquisa == credencial['serviço']:
            encontrado = True
            print(f'=======================')
            print(f"Serviço: {credencial['serviço']}")
            print(f"Utilizador: {credencial['utilizador']}")
            print(f"Password: {credencial['password']}")
            print(f'=======================\n')
    if encontrado == False:
        print('Credencial não encontrada\n')

def remover_credencial():
    encontrado = False

    pesquisa = input(f'Qual a credencial que pretende remover?\n')

    for credencial in credenciais:

        if pesquisa == credencial['serviço']:
            encontrado = True
            credenciais.remove(credencial)
            guardar_credenciais()
            print('Credencial removida com sucesso\n')
            #print('Credencial encontrada')

    if encontrado == False:
        print('Credencial não encontrada\n')

def gerar_password():
    try:
        quantidade = int(input('Quantos caracteres deseja que a sua password tenha?\n'))
        caracteres = string.ascii_letters + string.digits + string.punctuation
        password = ''
        if quantidade > 0:
            for i in range(quantidade):
                password += secrets.choice(caracteres)
        
            print(f'{password}')

            serviço = input(f'Qual serviço gostaria de adicionar? \n')
            utilizador = input(f'Qual o seu utilizador? \n')

            credencial = {
            'serviço': serviço,
            'utilizador': utilizador,
            'password': password
            }

            credenciais.append(credencial)
            guardar_credenciais()
            print(f'Credencial guardada com sucesso!')
        else:
            print(f'A quantidade tem de ser superior a zero!')
            return

    except ValueError:
        print(f'Ocorreu um erro, tente escrever um número')
        return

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
        pesquisar_credencial()
    elif escolha == '4':
        remover_credencial()
    elif escolha == '5':
        gerar_password()
    elif escolha == '6':
        programa = False
    else:
        print(f'Erro, opção não encontrada!\n')
    