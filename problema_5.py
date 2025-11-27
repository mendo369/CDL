def primer_no_repetido_prefijos(cadena):
    """Para cada prefijo devuelve el primer carácter no repetido o '#'."""
    raise NotImplementedError("Implementa la lógica de prefijos no repetidos")


### Por favor no modifiques el codigo de abajo
if __name__ == "__main__":
    cadena = "aabc"
    esperado = "a#bb"
    try:
        resultado = primer_no_repetido_prefijos(cadena)
        if resultado == esperado:
            print("Test único passed")
        else:
            print(f"Test único failed: se esperaba {esperado} y se obtuvo {resultado}")
    except NotImplementedError as exc:
        print(f"Test único inconcluso: {exc}")