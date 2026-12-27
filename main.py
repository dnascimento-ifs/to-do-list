# Fluxo mais básico de todos
# 1. adicionar tarefa
# 2. visualizar tarefa
# 3. concluir tarefa

id_tarefa = 0
descricao_tarefa = str(input('Insira aqui sua tarefa: '))
estado_tarefa = 'Pendente'

print(f"""{'-=' * 26}
|{'---------- MENU ----------':^50}|
|{'TO-DO LIST':^50}|
|{'-' * 26:^50}|
|{'-=' * 25}|
|{' ' * 50}|
|{'  [ 1 ] Visualizar Lista de Tarefas':<50}|
|{'  [ 2 ] Concluir Tarefa':<50}|
|{' ' * 50}|
{'-=' * 26}
""")

# Como encurto isso?
# {'---------- MENU ----------':^50}

opcao_user = int(input('Sua Opção: '))
print(f'{'-=' * 25}')

match opcao_user:
    case 1:
        print(f'[ ] {descricao_tarefa} - Estado: {estado_tarefa}')
    case 2:
        estado_tarefa = 'Concluída'
        print(f'[x] {descricao_tarefa} - Estado: {estado_tarefa}')
