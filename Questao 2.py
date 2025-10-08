def criar_pessoa(nome: str, idade: int, id: int):
    return {"id": id, "nome": nome, "idade": idade}

def adicionar_gostos(pessoas: list, gostos: list):
  
    gostos_dict = {g["id"]: g["gostos"] for g in gostos}
    
    for pessoa in pessoas:
        pessoa["gostos"] = gostos_dict.get(pessoa["id"], [])
  
    return pessoas[:5]


pessoas = [
    criar_pessoa("Guilherme", 25, 1),
    criar_pessoa("Jose", 30, 2),
    criar_pessoa("Nolasco", 22, 3),
    criar_pessoa("Alexandre", 28, 4),
    criar_pessoa("Paulo", 26, 5),
    criar_pessoa("Felipe", 27, 6)
]

gostos = [
    {"id": 1, "gostos": ["música", "cinema"]},
    {"id": 2, "gostos": ["esportes", "viajar"]},
    {"id": 3, "gostos": ["leitura", "arte"]},
    {"id": 4, "gostos": ["cozinhar", "fotografia"]},
    {"id": 5, "gostos": ["pintar", "dança"]},
    {"id": 6, "gostos": ["hobbies", "jogar"]}
]

resultado = adicionar_gostos(pessoas, gostos)
print(resultado)
