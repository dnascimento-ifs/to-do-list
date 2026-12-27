lista_tarefas = []

encerrar_programa = False
index_tarefa = 0
quant_exclusoes = 0

while not encerrar_programa:
    print(f"""{'-=' * 26}
|{'MENU':^50}|
|{'TO-DO LIST':^50}|
|{'-=' * 25}|
|{' ' * 50}|
|{'  [ 1 ] Adionar Tarefa':<50}|
|{'  [ 2 ] Visualizar Lista de Tarefas':<50}|
|{'  [ 3 ] Editar Tarefa':<50}|
|{'  [ 4 ] Excluir Tarefa':<50}|
|{'  [ 5 ] Sair do Programa':<50}|
|{' ' * 50}|
{'-=' * 26}""")

    opcao_user = int(input('Sua Opção: '))
    print(f'{'-=' * 26}')

    match opcao_user:
        case 1:
            id_tarefa = index_tarefa
            descricao_tarefa = str(input('\nInsira aqui sua tarefa: '))
            print()
            estado_tarefa = 'Pendente'

            lista_tarefas.append(
                {
                    'id_tarefa': id_tarefa,
                    'descricao_tarefa': descricao_tarefa,
                    'estado_tarefa': estado_tarefa
                }
            )

            index_tarefa += 1

        case 2:
            print(f'\n{'-=' * 26}')
            print(f'|{'LISTA DE TAREFAS':^50}|')
            print(f'{'-=' * 26}')
            for i in range(0, len(lista_tarefas)):
                marca_estado = ''
                if 'Concluída' in lista_tarefas[i]['estado_tarefa']:
                    marca_estado = 'x'
                else:
                    marca_estado = ' '
                    
                print(f'\n[{marca_estado}] {lista_tarefas[i]['descricao_tarefa']} - Estado: {lista_tarefas[i]['estado_tarefa']}', end='')
                print(f' - Id: {lista_tarefas[i]['id_tarefa']}')
            print(f'\n{'-=' * 26}')
            print()

        case 3:
            print(f"""\n{'-=' * 26}
|{'MENU DE EDIÇÃO':^50}|
{'-=' * 26}
|{' ' * 50}|
|{'  [ 1 ] Alterar Estado da Tarefa':<50}|
|{'  [ 2 ] Alterar Descrição da Tarefa':<50}|
|{' ' * 50}|
{'-=' * 26}""")

            opcao_user = int(input('Sua Opção: '))
            print(f'{'-=' * 26}')

            match opcao_user:
                case 1:
                    id_tarefa = int(input('Id da Tarefa que deseja concluir: '))
                    lista_tarefas[id_tarefa - quant_exclusoes]['estado_tarefa'] = 'Concluída'

                    print(f"""\n{'-=' * 26}
|{'Selecione o Estadi da Tarefa':^50}|
{'-=' * 26}
|{' ' * 50}|
|{'  [ 1 ] Concluído':<50}|
|{'  [ 2 ] Pendente':<50}|
|{' ' * 50}|
{'-=' * 26}""")

                    opcao_user = int(input('Sua Opção: '))
                    print(f'{'-=' * 26}')

                    match opcao_user:
                        case 1:
                            lista_tarefas[id_tarefa - quant_exclusoes]['estado_tarefa'] = 'Concluído'

                        case 2:
                            lista_tarefas[id_tarefa - quant_exclusoes]['estado_tarefa'] = 'Pendente'    

                case 2:
                    id_tarefa = int(input('Id da Tarefa que deseja alterar: '))
                    descricao_tarefa = str(input('\nInsira aqui sua tarefa: '))
                    print()

                    lista_tarefas[id_tarefa - quant_exclusoes]['descricao_tarefa'] = descricao_tarefa

        case 4:
            id_tarefa = int(input('Id da Tarefa a ser Excluída: '))
            lista_tarefas.pop(id_tarefa)
            quant_exclusoes += 1

        case 5:
            encerrar_programa = True
