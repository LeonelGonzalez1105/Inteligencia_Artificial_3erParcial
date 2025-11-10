def heapify(arr, n, i):
    """Función para 'hundir' un nodo y mantener la propiedad del Max-Heap."""
    largest = i     # Inicializa el más grande como la raíz
    left = 2 * i + 1
    right = 2 * i + 2

    # Verifica si el hijo izquierdo existe y es mayor que la raíz
    if left < n and arr[left] > arr[largest]:
        largest = left

    # Verifica si el hijo derecho existe y es mayor que el 'largest' actual
    if right < n and arr[right] > arr[largest]:
        largest = right

    # Si 'largest' no es la raíz, intercambia y sigue hundiendo
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

def heap_sort(arr):
    n = len(arr)

    # 1. Construir el Max-Heap (empezando desde el último nodo no-hoja)
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # 2. Extraer elementos uno por uno
    for i in range(n - 1, 0, -1):
        # Intercambia la raíz (máximo) con el último elemento
        arr[i], arr[0] = arr[0], arr[i]
        
        # Llama a heapify en el heap reducido (tamaño 'i')
        heapify(arr, i, 0)
    
    return arr

# --- Demostración ---
lista_demo = [64, 25, 12, 22, 11, 90, 34]
print(f"HeapSort: {heap_sort(lista_demo.copy())}")