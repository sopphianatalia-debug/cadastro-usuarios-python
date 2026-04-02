from funcoes import*

while True: 
    print('\n ===== SISTEMA DE USUÁRIOS =====')
    print(' 1 - Cadastrar usuário')
    print('2 - Listar usuários')
    print('3 - Buscar usuário')
    print('4 - Remover usuário')
    print('5 - Editar usuário')
    print('0 - Sair')

    opcao = input('Escolha uma opção: ')

    try:
        if opcao == '1':
            usuario = cadastro_usuario()
            salvar_usuario(usuario)

        elif opcao == '2': 
            listar_usuarios()

        elif opcao == '3': 
            buscar_usuario()     

        elif opcao == '4':
            remover_usuario()

        elif opcao == '5': 
            editar_usuario()

        elif opcao == '0':
            print('Saindo do sistema...')

        else: 
            print('Opção inválida.')    

    except ValueError as e: 
        print(f'Erro: {e}')                      