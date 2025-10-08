def top_tres_maiores(numeros: list[int]) -> list[int]:
    numeros.sort(reverse=True)
    return numeros[:3]


lista = [10, 4, 25, 8, 60, 15, 2]
print(top_tres_maiores(lista))  