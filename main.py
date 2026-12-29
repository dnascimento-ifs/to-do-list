from json import load
from salvar import salvar

with open('lista_tarefas.json', 'r', encoding='utf-8') as arq:
    copia_json = load(arq)
lista_tarefas = copia_json

encerrar_programa = False

with open('index.json', 'r', encoding='utf-8') as i:
    index = load(i)
index_tarefa = index

while not encerrar_programa:
    print(f"""{'-=' * 26}
|{'MENU':^50}|
|{'TO-DO LIST':^50}|
|{'-=' * 25}|
|{' ' * 50}|
|{'  [ 1 ] Adicionar Tarefa':<50}|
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
            id_tarefa = index_tarefa['index']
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

            index_tarefa['index'] += 1
            salvar('lista_tarefas.json', lista_tarefas)
            salvar('index.json', index_tarefa)

        case 2:
            print(f'\n\n{'-=' * 26}')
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

                    print(f"""\n{'-=' * 26}
|{'Selecione o Estado da Tarefa':^50}|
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
                            for tarefa in lista_tarefas:
                                if tarefa['id_tarefa'] == id_tarefa:
                                    tarefa['estado_tarefa'] = 'Concluída'

                        case 2:
                            for tarefa in lista_tarefas:
                                if tarefa['id_tarefa'] == id_tarefa:
                                    tarefa['estado_tarefa'] = 'Pendente'    

                case 2:
                    id_tarefa = int(input('Id da Tarefa que deseja alterar: '))
                    descricao_tarefa = str(input('\nInforme uma nova descrição: '))
                    print()

                    for tarefa in lista_tarefas:
                        if tarefa['id_tarefa'] == id_tarefa:
                            tarefa['descricao_tarefa'] = descricao_tarefa

            salvar('lista_tarefas.json', lista_tarefas)

        case 4:
            id_tarefa = int(input('Id da Tarefa a ser Excluída: '))
            for tarefa in lista_tarefas:
                if tarefa['id_tarefa'] == id_tarefa:
                    lista_tarefas.remove(tarefa)

            salvar('lista_tarefas.json', lista_tarefas)

        case 5:
            encerrar_programa = True
            salvar('lista_tarefas.json', lista_tarefas)
