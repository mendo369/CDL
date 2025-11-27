class Queue:

    def __init__(self):
        self.head = 0
        self.tail = -1
        self.e = []

    def enqueue(self,x):
        self.e.append(x)
        self.tail = self.tail + 1

    def dequeue(self):
        if len(self.e) == 0:
            return None
        else:
            v = self.e.pop(0)
            self.tail = self.tail - 1
            return v

    def first(self):
        return self.e[0]

    def last(self):
        return self.e[-1]

    def size(self):
        return len(self.e)

    def isEmpty(self):
        return len(self.e) == 0 




def diferencia(arr):
    """Calcula las diferencias únicas entre los dos máximos en subarreglos."""
    # Usamos la cola para recorrer los elementos
    q = Queue()
    for val in arr:
        q.enqueue(val)

    # Extraemos los elementos de la cola y almacenamos en una lista
    elementos = []
    while not q.isEmpty():
        elementos.append(q.dequeue())

    # Eliminamos duplicados manteniendo el orden
    unicos = []
    for val in elementos:
        if val not in unicos:
            unicos.append(val)

    # Ahora buscamos el primer y segundo máximo manualmente
    if len(unicos) < 2:
        return 0  # No hay suficientes únicos

    # Inicializamos máximo y segundo máximo
    max1 = float('-inf')
    max2 = float('-inf')

    for val in unicos:
        if val > max1:
            max2 = max1
            max1 = val
        elif val > max2 and val != max1:
            max2 = val

    return max1 - max2



### Por favor no modifiques el codigo de abajo
if __name__ == "__main__":
    arr = [5, 1, 3]
    esperado = 2
    try:
        resultado = diferencia(arr)
        if resultado == esperado:
            print("Test único passed")
        else:
            print(f"Test único failed: se esperaba {esperado} y se obtuvo {resultado}")
    except NotImplementedError as exc:
        print(f"Test único inconcluso: {exc}")
