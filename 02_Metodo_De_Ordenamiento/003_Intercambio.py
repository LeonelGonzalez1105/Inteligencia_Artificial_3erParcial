def bubble_sort(arr):
    n = len(arr)
    # Recorre todos los elementos
    for i in range(n):
        # Un indicador para optimizar: si no hay intercambios, la lista está ordenada
        swapped = False
        
        # Los últimos 'i' elementos ya están en su lugar
        for j in range(0, n - i - 1):
            # Intercambia si el elemento actual es mayor que el siguiente
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
                
        # Si no hubo intercambios en esta pasada, termina
        if not swapped:
            break
    return arr

# --- Demostración ---
lista_demo = [64, 25, 12, 22, 11]
print(f"Intercambio (Burbuja): {bubble_sort(lista_demo.copy())}")