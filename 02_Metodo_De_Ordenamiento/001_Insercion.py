def insertion_sort(arr):
    # Recorre desde el segundo elemento (índice 1)
    for i in range(1, len(arr)):
        key = arr[i]  # El elemento a insertar
        j = i - 1     # El último índice de la sublista ordenada
        
        # Mueve los elementos de la sublista ordenada que son mayores que 'key'
        # una posición a la derecha
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        
        # Inserta 'key' en su posición correcta
        arr[j + 1] = key
    return arr

# --- Demostración ---
lista_demo = [64, 25, 12, 22, 11]
print(f"Inserción: {insertion_sort(lista_demo.copy())}")