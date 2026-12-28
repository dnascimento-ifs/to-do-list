# Convertendo um dicionário em json
import json

dados = {'canal': 'Lan Code', 'mensagem': 'Se Inscreva'}
json_string = json.dumps(dados, indent=4)

print(json_string)
