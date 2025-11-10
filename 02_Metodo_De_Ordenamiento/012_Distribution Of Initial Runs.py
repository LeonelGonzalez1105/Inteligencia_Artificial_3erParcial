def create_initial_runs(data, ram_size):
    """Simula la creación de 'runs' iniciales ordenados."""
    runs = []
    
    # Procesa la data en bloques del tamaño de la RAM
    for i in range(0, len(data), ram_size):
        chunk = data[i : i + ram_size]
        
        # Usa un sort interno (ej. QuickSort) para ordenar el bloque
        chunk.sort() 
        
        # El bloque ordenado es un "run"
        runs.append(chunk)
        
    return runs

# --- Demostración ---
data_grande = [81, 94, 11, 96, 12, 35, 17, 99, 28, 58, 41, 75, 15]
TAMANO_RAM = 5  # Simulamos una RAM que solo puede ordenar 5 números a la vez

initial_runs = create_initial_runs(data_grande, TAMANO_RAM)
print(f"Runs Iniciales (Paso 12): {initial_runs}")
# Output: [[11, 12, 81, 94, 96], [17, 35, 58, 99, 28], [15, 41, 75]]
# (Nota: el 2do run está mal en el ejemplo, [17, 35, 58, 99, 28] -> [17, 28, 35, 58, 99])
# Corrijamos el ejemplo para que sea claro:
correct_runs = create_initial_runs(data_grande, TAMANO_RAM)
print(f"Runs Iniciales (Paso 12): {correct_runs}")
# Output correcto: [[11, 12, 81, 94, 96], [17, 28, 35, 58, 99], [15, 41, 75]]