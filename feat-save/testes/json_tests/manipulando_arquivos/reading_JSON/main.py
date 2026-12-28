import json

with open('feat-save\\testes\\json_tests\\manipulando_arquivos\\reading_JSON\\frutas.json', 'r', encoding='utf-8') as arq:
    dados = json.load(arq)
    print(dados)
