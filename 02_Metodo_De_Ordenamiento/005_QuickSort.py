def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivot = arr[len(arr) // 2]  # Elegimos un pivote (la mitad)
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        
        # Llamada recursiva
        return quick_sort(left) + middle + quick_sort(right)

# --- Demostración ---
lista_demo = [64, 25, 12, 22, 11]
print(f"QuickSort: {quick_sort(lista_demo.copy())}")