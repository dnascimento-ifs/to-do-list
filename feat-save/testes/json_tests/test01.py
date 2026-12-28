import json

# Dados no formato JSON, mas é um valor do tipo string.
json_string = """{
    "nome": "Davi",
    "idade": 16,
    "cidade": "Tobias Barreto",
    "profissao": "Programador"
}"""

# Convertendo a string para um dicionário
dados = json.loads(json_string)

print(dados)
# A principal vantagem é essa quando convertemos para um dicionário,
# no tipo string não podemos manipular os valores das suas chaves.
# Coloca a linha a baixo como comentário:
# print(dados['cidade'])
# Agora roda esse comando, tira a "#".
print(json_string['nome'])
# Vai dar um erro: TypeError: string indices must be integers, not 'str'
# quer dizer que sting não tem indíces do tipo str, as chaves do dict.
