def bubble_sort(arr):
    n = len(arr)
    
    # Recorre 'n' veces (una por cada elemento)
    for i in range(n):
        
        # Un indicador para saber si hubo intercambios en esta pasada
        swapped = False
        
        # Bucle interno que hace las comparaciones de pares
        # n-i-1 porque los últimos 'i' elementos ya están ordenados
        for j in range(0, n - i - 1):
            
            # Compara el elemento actual con el siguiente
            if arr[j] > arr[j + 1]:
                # Si están en el orden incorrecto, intercambia
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True  # Marca que sí hubo un cambio
                
        # --- Optimización ---
        # Si 'swapped' sigue siendo False después del bucle interno,
        # significa que no hubo ningún cambio, por lo tanto,
        # la lista ya está ordenada y podemos salir.
        if not swapped:
            break
            
    return arr

# --- Demostración con el ejemplo ---
lista_demo = [5, 1, 4, 2, 8]
print(f"Lista original: {lista_demo}")
lista_ordenada = bubble_sort(lista_demo.copy())
print(f"Lista ordenada: {lista_ordenada}")