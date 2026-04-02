import json

ARQUIVO = "usuarios.json"

def carregar_usuarios():
    try: 
       with open(ARQUIVO,"r") as arquivo: 
           return json.load(arquivo)
    except (FileNotFoundError,json.JSONDecodeError):
        return []    

def salvar_todos(usuarios):
    with open(ARQUIVO,"w") as arquivo: 
        json.dump(usuarios,arquivo,indent=4)

def cadastro_usuario(): 
    nome = input('Digite seu nome: ').strip()

    if not nome: 
        raise ValueError('Nome inválido.')
    
    idade = int(input('Digite sua idade: '))
    if idade < 0: 
        raise ValueError('Idade inválida.')
    
    salario = float(input('Digite seu salário: '))
    if salario < 0: 
        raise ValueError('Salário inválido.')
    
    return {
        'nome': nome,
        'idade':idade,
        'salario': salario
    }

def salvar_usuario(usuario):
    usuarios = carregar_usuarios()
    usuarios.append(usuario)
    salvar_todos(usuarios)
    print('Usuário salvo com sucesso')


def listar_usuarios():
   usuarios = carregar_usuarios()

   if not usuarios:
    print('Nenhum usuário cadastrado.')
    return 
   
   print('\n Lista de usuários:\n')
   for u in usuarios: 
       nome = u["nome"].ljust(20,".")
       idade = u["idade"]
       salario = f'{u["salario"]:.2f}'.rjust(10,'0')

       print(f'nome:{nome} | idade:{idade} | salario:{salario}')

    
def buscar_usuario():
    nome_busca = input('Digite nome para busca: ').strip().lower()

    usuarios = carregar_usuarios()
    encontrados = [u for u in usuarios if nome_busca in u["nome"].strip().lower()]

    if not encontrados:
        print("Nenhum salário encontrado.")
        return
    
    print('\n Usuários encontrados: \n')
    for u in encontrados:
        print(f'Nome:{u["nome"]} | Idade:{u["idade"]} | Salário: {u["salario"]}')

def remover_usuario():
    nome_remover = input('Digite o nome do usuário que deseja remover: ').lower()
    
    usuarios = carregar_usuarios()
    novos = [u for u in usuarios if u["nome"].lower() != nome_remover]

    if len(usuarios) == len(novos):
        print('Usuário não encontrado.')

    else:
        salvar_todos(novos)
        print('Usuário removido com sucesso!')    

def editar_usuario():
    nome_busca = input('Digite o nome que deseja editar: ').strip().lower()

    usuarios = carregar_usuarios()
    encontrado = False

    for u in usuarios: 
        if u ["nome"].strip().lower() == nome_busca:
            print(f'Usuário encontrado: {u}')

            novo_nome = input('Novo nome: ').strip().lower()
            nova_idade = input('Nova idade: ')
            novo_salario = input('Novo salário: ')

            if novo_nome:
                u["nome"] = novo_nome
            if nova_idade:
                u["idade"] = int(nova_idade)
            if novo_salario:
                u["salario"] = float(novo_salario)     

            encontrado = True
            break

        if encontrado:
            salvar_todos(usuarios)
            print('Usuário editado com sucesso.')
        else: 
            print('Usuário não encontrado')
                     


                      

