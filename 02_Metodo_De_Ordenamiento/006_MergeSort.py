def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        L = arr[:mid]  # Mitad izquierda
        R = arr[mid:]  # Mitad derecha

        # Llamada recursiva para ordenar ambas mitades
        merge_sort(L)
        merge_sort(R)

        # Proceso de "Mezcla" (Merge)
        i = j = k = 0
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1

        # Copia los elementos restantes (si los hay)
        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1
        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1
    return arr

# --- Demostración ---
lista_demo = [64, 25, 12, 22, 11]
print(f"MergeSort: {merge_sort(lista_demo.copy())}")