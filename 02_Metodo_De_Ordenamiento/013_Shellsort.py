def shell_sort(arr):
    n = len(arr)
    # Inicia con un gap grande y lo reduce
    gap = n // 2
    
    while gap > 0:
        # Hacemos un InsertionSort "con gaps"
        for i in range(gap, n):
            temp = arr[i]
            j = i
            # Compara con el elemento 'gap' posiciones atrás
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = temp
        
        # Reduce el gap
        gap //= 2
    return arr

# --- Demostración ---
lista_demo = [64, 25, 12, 22, 11, 90, 34]
print(f"\nShellSort: {shell_sort(lista_demo.copy())}")