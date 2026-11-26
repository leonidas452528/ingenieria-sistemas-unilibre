def bubble_sort(lista, orden="asc"):
    """
    Ordena una lista usando el algoritmo de Burbuja.

    Args:
        lista: La lista a ordenar.
        orden: "asc" para ascendente, "desc" para descendente (por defecto "asc").

    Returns:
        La lista ordenada.
    """
    n = len(lista)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if (orden == "asc" and lista[j] > lista[j + 1]) or \
               (orden == "desc" and lista[j] < lista[j + 1]):
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista


def insertion_sort(lista, orden="asc"):
    """
    Ordena una lista usando el algoritmo de Inserción.

    Args:
        lista: La lista a ordenar.
        orden: "asc" para ascendente, "desc" para descendente (por defecto "asc").

    Returns:
        La lista ordenada.
    """
    for i in range(1, len(lista)):
        key = lista[i]
        j = i - 1
        while j >= 0 and \
              ((orden == "asc" and lista[j] > key) or \
               (orden == "desc" and lista[j] < key)):
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = key
    return lista


def selection_sort(lista, orden="asc"):
    """
    Ordena una lista usando el algoritmo de Selección.

    Args:
        lista: La lista a ordenar.
        orden: "asc" para ascendente, "desc" para descendente (por defecto "asc").

    Returns:
        La lista ordenada.
    """
    n = len(lista)
    for i in range(n - 1):
        min_max_index = i
        for j in range(i + 1, n):
            if (orden == "asc" and lista[j] < lista[min_max_index]) or \
               (orden == "desc" and lista[j] > lista[min_max_index]):
                min_max_index = j
        if i != min_max_index:
            lista[i], lista[min_max_index] = lista[min_max_index], lista[i]
    return lista


def intercambio_directo_sort(lista, orden="asc"):
    """
    Ordena una lista usando el algoritmo de Intercambio Directo.

    Args:
        lista: La lista a ordenar.
        orden: "asc" para ascendente, "desc" para descendente (por defecto "asc").

    Returns:
        La lista ordenada.
    """
    n = len(lista)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if (orden == "asc" and lista[i] > lista[j]) or \
               (orden == "desc" and lista[i] < lista[j]):
                lista[i], lista[j] = lista[j], lista[i]
    return lista


def shell_sort(lista, orden="asc"):
    """
    Ordena una lista usando el algoritmo de ShellSort.

    Args:
        lista: La lista a ordenar.
        orden: "asc" para ascendente, "desc" para descendente (por defecto "asc").

    Returns:
        La lista ordenada.
    """
    n = len(lista)
    gap = n // 2
    while gap > 0:
        for i in range(gap, n):
            temp = lista[i]
            j = i
            while j >= gap and \
                  ((orden == "asc" and lista[j - gap] > temp) or \
                   (orden == "desc" and lista[j - gap] < temp)):
                lista[j] = lista[j - gap]
                j -= gap
            lista[j] = temp
        gap //= 2
    return lista