import pandas as pd


def criar_pessoa(nome: str, idade: int, id: int):
    return {"id": id, "nome": nome, "idade": idade}


def adicionar_gostos(pessoas: list, gostos: list):
    pessoas_com_gostos = []
    for pessoa in pessoas:
        for g in gostos:
            if g["id"] == pessoa["id"]:
                pessoa["gostos"] = g["gostos"]
                break
        pessoas_com_gostos.append(pessoa)
    return pessoas_com_gostos[:5]  


def exportar_csv(pessoas: list, nome_arquivo: str):
    df = pd.DataFrame(pessoas)
    df.to_csv(nome_arquivo, index=False)
    print(f"Arquivo '{nome_arquivo}' exportado com sucesso!")


if __name__ == "__main__":
    
    pessoas = [
        criar_pessoa("Nolasco", 25, 1),
        criar_pessoa("Paulo", 30, 2),
        criar_pessoa("Pereira", 22, 3),
        criar_pessoa("Veras", 28, 4),
        criar_pessoa("Eduardo", 35, 5),
        criar_pessoa("Jose", 27, 6)
    ]

    
    gostos = [
        {"id": 1, "gostos": ["música", "cinema"]},
        {"id": 2, "gostos": ["esportes", "viagem"]},
        {"id": 3, "gostos": ["leitura", "fotografia"]},
        {"id": 4, "gostos": ["cozinha", "tecnologia"]},
        {"id": 5, "gostos": ["moda", "arte"]},
        {"id": 6, "gostos": ["jogos", "filmes"]}
    ]

    
    pessoas_com_gostos = adicionar_gostos(pessoas, gostos)

    
    exportar_csv(pessoas_com_gostos, "pessoas.csv")
