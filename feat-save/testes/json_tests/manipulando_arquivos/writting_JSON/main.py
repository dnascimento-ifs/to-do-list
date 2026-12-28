import json

frutas = {
    'frutas': [
        {
            'nome': 'Maçã',
            'preco': 2.34
        },
        {
            'nome': 'Banana',
            'preco': 1.56
        }
    ]
}

# Para colocar num arquivo json próprio
# NOTA PARA PESQUISAR: Como eu coloco para alterar um arquivo já existente,
# esse comando tá criando um novo arquivo JSON, sendo que eu queria alterar
# que já existe.
# Para resolver tem que passar o caminho completo dentro da pasta até os arquivos
with open('feat-save\\testes\\json_tests\\manipulando_arquivos\\writting_JSON\\frutas.json', 'w', encoding='utf-8') as arq:
    json.dump(frutas, arq, indent=4, ensure_ascii=False)
