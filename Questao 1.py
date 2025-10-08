def criar_pessoa(nome: str, idade: int, id: int):
    pessoa = {
        "id": id,
        "nome": nome,
        "idade": idade
    }
    return pessoa
p = criar_pessoa("Felipe", 25, 1)
print(p)
{'id': 1, 'nome': 'Felipe', 'idade': 25}
d = criar_pessoa("Paulo", 15, 2)
print(d)
{'id': 2, 'nome': 'Paulo', 'idade': 15}