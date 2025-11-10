import heapq

def balanced_multiway_merge(initial_runs, k_tapes=4):
    """Simula una mezcla K-vías (ej. 4 vías)."""
    
    if k_tapes % 2 != 0:
        raise ValueError("K debe ser par para K/2 de entrada y K/2 de salida")
    
    num_input_tapes = k_tapes // 2
    
    # 1. Distribuir runs en K/2 cintas
    tapes = [[] for _ in range(k_tapes)]
    for i, run in enumerate(initial_runs):
        tapes[i % num_input_tapes].append(run)
        
    print(f"  Distribuido en {num_input_tapes} cintas: {tapes[:num_input_tapes]}")

    # 2. Mezclar
    input_indices = list(range(0, num_input_tapes))
    output_indices = list(range(num_input_tapes, k_tapes))
    
    while True:
        output_tapes = [[] for _ in range(num_input_tapes)]
        
        # Contadores de cuántos runs hemos sacado de cada cinta de entrada
        run_counters = [0] * num_input_tapes
        
        # Índice de a qué cinta de salida escribir
        output_tape_idx = 0

        # Mientras haya runs para mezclar
        runs_to_merge_indices = [idx for idx in input_indices if run_counters[idx] < len(tapes[idx])]
        
        if not runs_to_merge_indices:
             # No hay más runs en las cintas de entrada. Terminamos.
             # Los resultados están en las cintas de salida anteriores
             break
        
        while runs_to_merge_indices:
            # Prepara los K/2 runs para la mezcla
            runs_to_merge = []
            for idx in runs_to_merge_indices:
                run_index = run_counters[idx]
                runs_to_merge.append(tapes[idx][run_index])
                run_counters[idx] += 1

            # Mezcla K/2 vías
            merged_run = list(heapq.merge(*runs_to_merge))
            
            # Escribe en la cinta de salida correspondiente
            tapes[output_indices[output_tape_idx % num_input_tapes]].append(merged_run)
            output_tape_idx += 1
            
            # Actualiza qué cintas de entrada tienen runs
            runs_to_merge_indices = [idx for idx in input_indices if run_counters[idx] < len(tapes[idx])]

        print(f"  Pasada: {tapes[output_indices[0]]}, {tapes[output_indices[1]]}")
        
        # Intercambia cintas de entrada y salida
        input_indices, output_indices = output_indices, input_indices
        
        # Limpia las (ahora) cintas de salida
        for idx in output_indices:
            tapes[idx] = []
        
        # Verifica si terminamos (1 run en una cinta, 0 en las demás)
        total_runs = sum(len(tape) for tape in tapes)
        if total_runs == 1:
            for tape in tapes:
                if tape:
                    return tape[0]

# --- Demostración ---
runs = [[11, 12, 81], [17, 28, 35], [15, 41, 75], [2, 5, 22], [90, 100], [3, 6]]
print("\n--- Balanced Multiway (4-way) ---")
print(f"Balanced Multiway (Final): {balanced_multiway_merge(runs, k_tapes=4)}")