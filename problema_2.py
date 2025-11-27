


def borrar_mitad(stack):
    """Elimina el elemento central de una pila usando únicamente sus operaciones."""
    raise NotImplementedError("Implementa la lógica para borrar el elemento medio")



### Por favor no modifiques el codigo de abajo
if __name__ == "__main__":
    pila = [10, 20, 30, 40, 50]
    esperado = [10, 20, 40, 50]  # de base a tope
    try:
        borrar_mitad(pila)
        if pila == esperado:
            print("Test único passed")
        else:
            print(f"Test único failed: se esperaba {esperado} y se obtuvo {pila}")
    except NotImplementedError as exc:
        print(f"Test único inconcluso: {exc}")