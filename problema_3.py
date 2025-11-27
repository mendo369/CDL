
def siguiente_mayor(arr):
    """Encuentra el siguiente elemento mayor para cada posición del arreglo."""
    raise NotImplementedError("Implementa la búsqueda del siguiente mayor")


### Por favor no modifiques el codigo de abajo
if __name__ == "__main__":
    arr = [1, 3, 2, 4]
    esperado = [3, 4, 4, -1]
    try:
        resultado = siguiente_mayor(arr)
        if resultado == esperado:
            print("Test único passed")
        else:
            print(f"Test único failed: se esperaba {esperado} y se obtuvo {resultado}")
    except NotImplementedError as exc:
        print(f"Test único inconcluso: {exc}")

