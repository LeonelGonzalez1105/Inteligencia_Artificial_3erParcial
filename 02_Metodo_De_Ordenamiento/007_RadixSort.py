# RadixSort necesita un sub-algoritmo estable, usualmente CountingSort
def counting_sort_for_radix(arr, exp):
    n = len(arr)
    output = [0] * n
    count = [0] * 10  # Contador para los 10 dígitos (0-9)

    # Almacena el conteo de ocurrencias en count[]
    for i in range(n):
        index = (arr[i] // exp) % 10
        count[index] += 1

    # Cambia count[i] para que contenga la posición real de este dígito en output[]
    for i in range(1, 10):
        count[i] += count[i - 1]

    # Construye el array de salida
    i = n - 1
    while i >= 0:
        index = (arr[i] // exp) % 10
        output[count[index] - 1] = arr[i]
        count[index] -= 1
        i -= 1

    # Copia el array de salida a arr[], para que arr[] contenga los números ordenados
    for i in range(n):
        arr[i] = output[i]

def radix_sort(arr):
    # Encuentra el número máximo para saber cuántos dígitos tiene
    max_num = max(arr)
    
    # 'exp' es 10^i donde i es el número de dígito actual (1, 10, 100...)
    exp = 1
    while max_num // exp > 0:
        counting_sort_for_radix(arr, exp)
        exp *= 10
    return arr

# --- Demostración ---
lista_demo = [170, 45, 75, 90, 802, 24, 2, 66]
print(f"RadixSort: {radix_sort(lista_demo.copy())}")