class Stack:
    def __init__(self ,top=-1):
        self.e = []
        self.tope = top

    def top(self):
        return self.e[self.tope]
    
    def push(self, x):
       self.e.append(x)
       self.tope = self.tope + 1

    def pop(self):
        v = self.e.pop(-1)
        self.tope = self.tope - 1
        return v
    
    def size(self):
        return self.tope + 1
    
    def isEmpty(self):
        if self.tope < 0:
            return True
        else : 
            return False
    
    def ver(self):
        inv = self.e[:]
        inv.reverse()
        print(inv)

def intervalo_acciones(arr):
    """Calcula el intervalo de acciones para cada día."""
    n = len(arr)
    result = [0] * n
    s = Stack()

    for i in range(n):
        # Mientras la pila no esté vacía y el precio actual sea mayor o igual al precio en el índice en la cima
        while not s.isEmpty() and arr[s.top()] <= arr[i]:
            s.pop()

        # Si la pila está vacía, significa que no hay precios mayores antes
        if s.isEmpty():
            result[i] = i + 1
        else:
            # La diferencia entre el índice actual y el índice en la cima de la pila
            result[i] = i - s.top()

        # Agregamos el índice actual a la pila
        s.push(i)

    return result


### Por favor no modifiques el codigo de abajo
if __name__ == "__main__":
    arr = [100, 80, 60, 120]
    esperado = [1, 1, 1, 4]
    try:
        resultado = intervalo_acciones(arr)
        if resultado == esperado:
            print("Test único passed")
        else:
            print(f"Test único failed: se esperaba {esperado} y se obtuvo {resultado}")
    except NotImplementedError as exc:
        print(f"Test único inconcluso: {exc}")

