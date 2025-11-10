def find_natural_runs(data):
    """Encuentra 'runs' naturales en los datos."""
    if not data:
        return []
    
    runs = []
    current_run = [data[0]]
    for i in range(1, len(data)):
        if data[i] >= data[i-1]:
            current_run.append(data[i])
        else:
            runs.append(current_run)
            current_run = [data[i]]
    runs.append(current_run)
    return runs

def natural_merging(data):
    """Simula una mezcla natural."""
    
    # 1. Encontrar runs naturales (en lugar de crearlos con RAM_SIZE)
    natural_runs = find_natural_runs(data)
    print(f"  Runs Naturales: {natural_runs}")
    
    # 2. El resto es idéntico a Straight Merging, usando esos runs
    return straight_merging_2way(natural_runs) # Reutilizamos la lógica anterior

# --- Demostración ---
data_con_orden = [11, 12, 81, 94, 17, 28, 35, 99, 15, 41, 75]
print("\n--- Natural Merging ---")
print(f"Natural Merging (Final): {natural_merging(data_con_orden)}")