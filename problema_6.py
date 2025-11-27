class Nodo:
    def __init__(self,k):
        self.key = k
        self.next = None

class SingleLinkedList:

    def __init__(self):
        self.head = None
        self.tail = None

    def insert_at_begin(self,x):
        n = Nodo(x)
        n.next = self.head
        self.head = n

    def insert_at_end(self,x):
        pass

    def delete_from_begin(self):
        if self.head is None:
            return "Vacia"
        self.head = self.head.next

    def delete_from_end(self):
        pass

    def succesor(self,x):
        n = self.search(x)
        if n != None:
            return n.next.key
        return "no existe"

    def print_list(self):
        t = self.head
        while t:
            print(t.key,end=' -> ')
            t = t.next
        print(None)

    def search(self, x):
        current = self.head
        pos = 0
        while current:
            if current.key == x:
                return current
            current = current.next
            pos = pos + 1
        return None

def construir_lista(valores):
    """Crea una lista enlazada a partir de una lista de enteros."""
    if not valores:
        return None
    head = Nodo(valores[0])
    current = head
    for val in valores[1:]:
        current.next = Nodo(val)
        current = current.next
    return head

def lista_a_python(cabeza):
    """Convierte una lista enlazada en una lista de enteros."""
    resultado = []
    current = cabeza
    while current:
        resultado.append(current.key)
        current = current.next
    return resultado

def intercalar_listas(cabeza_a, cabeza_b):
    """Inserta nodos de la lista B en la lista A en posiciones alternas."""
    dummy = Nodo(0)
    dummy.next = cabeza_a
    prev = dummy
    current_a = cabeza_a
    current_b = cabeza_b

    while current_a and current_b:
        # Insertar nodo de B después de A
        next_b = current_b.next

        current_b.next = current_a.next
        current_a.next = current_b

        # Avanzar punteros
        prev = current_b
        current_a = current_a.next.next
        current_b = next_b

    # Si quedan nodos en B, devolver desde ese punto
    return dummy.next, current_b

### Por favor no modifiques el codigo de abajo
if __name__ == "__main__":
    lista_a = construir_lista([1, 2, 3])
    lista_b = construir_lista([4, 5, 6, 7, 8])
    esperado_a = [1, 4, 2, 5, 3, 6]
    esperado_b = [7, 8]
    try:
        nueva_a, nueva_b = intercalar_listas(lista_a, lista_b)
        pasa_a = lista_a_python(nueva_a) == esperado_a
        pasa_b = lista_a_python(nueva_b) == esperado_b
        if pasa_a and pasa_b:
            print("Test único passed")
        else:
            print(
                "Test único failed: "
                f"se esperaba A={esperado_a}, B={esperado_b} "
                f"y se obtuvo A={lista_a_python(nueva_a)}, B={lista_a_python(nueva_b)}"
            )
    except NotImplementedError as exc:
        print(f"Test único inconcluso: {exc}")