from json import dump

def salvar(caminho, arquivo):
    with open(caminho, 'w', encoding='utf-8') as arq:
        dump(arquivo, arq, indent=4, ensure_ascii=False)
