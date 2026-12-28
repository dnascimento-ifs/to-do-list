# Convertendo string em formato JSON para dicionário python
import json

json_string = """{
    "livros": [
        {
            "titulo": "A Revolução dos Bichos",
            "autor": "George Orwell",
            "ano_publicacao": 1945,
            "genero": "Ficção Política",
            "editora": "Companhia das Letras"
        },
        {
            "titulo": "1984",
            "autor": "George Orwell",
            "ano_publicacao": 1949,
            "genero": "Ficção Distópica",
            "editora": "Companhia das Letras"
        },
        {
            "titulo": "Dom Quixote",
            "autor": "Miguel de Cervantes",
            "ano_publicacao": 1605,
            "genero": "Romance",
            "editora": "Editora Nova Fronteira"
        }
    ]
}"""

dados = json.loads(json_string)

for livro in dados['livros']:
    titulo = livro['titulo']
    autor = livro['autor']

    print(f'Título: {titulo}\nAutor: {autor}\n')
