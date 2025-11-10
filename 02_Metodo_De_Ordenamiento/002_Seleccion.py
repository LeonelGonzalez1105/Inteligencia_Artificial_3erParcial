def selection_sort(arr):
    # Recorre toda la lista
    for i in range(len(arr)):
        # Encuentra el índice del elemento mínimo en la parte no ordenada
        min_idx = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
                
        # Intercambia el elemento mínimo encontrado con el primer elemento no ordenado
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

# --- Demostración ---
lista_demo = [64, 25, 12, 22, 11]
print(f"Selección: {selection_sort(lista_demo.copy())}")