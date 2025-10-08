def ordenar_lista(numeros: list[int]) -> list[int]:
    return sorted(numeros)


lista = [5, 2, 9, 1, 7, 3]
lista_ordenada = ordenar_lista(lista)
print("Lista original:", lista)
print("Lista ordenada:", lista_ordenada)