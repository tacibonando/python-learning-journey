# exercício 10 - cadastro de produtos

# import os # importa o módulo que permite interagir com o sistema operacional.

produtos = ['Notebook', 'Mouse', 'Teclado', 'Headset', 'Monitor'] 

while True:
    # os.system('cls') # executa o comando de limpeza do Windows.

    print('--- CADASTRO DE PRODUTOS ---')
    menu = input('1. Cadastrar produto\n 2. Remover produto\n 3. Exibir produtos\n 4. Quantidade de produtos\n 5. Encerrar programa\n Escolha uma opção: ')
    if menu == '1':
        produto = input('Digite o nome do produto: ')
        if produtos:
            if produto not in produtos: # not in - verifica se o elemento não está na lista
                produtos.append(produto) 
                print('Produto cadastrado com sucesso.')
            else:
                print('Produto já cadastrado.')
        else:
            print('Nome de produto inválido.')
    elif menu == '2':
        produto = input('Digite o nome do produto que deseja remover: ')
        if produto in produtos:
            produtos.remove(produto)
        else:
            print('Produto não encontrado.')
    elif menu == '3':
        if not produtos:
            print('Nenhum produto cadastrado.')
        else:
            print('Produtos cadastrados: ')
            for i, produto in enumerate(produtos, start=1):
                print(f'{i}. {produto}')
        
    elif menu == '4':
        print(f'Quantidade de produtos cadastrados: {len(produtos)}')
    elif menu == '5':
        print('Encerrando programa...')
        break
    else:
        print('Opção inválida. Tente novamente.')

