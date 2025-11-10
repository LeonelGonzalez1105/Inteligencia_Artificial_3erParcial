import heapq # heapq.merge es perfecto para mezclar listas ordenadas

def straight_merging_2way(initial_runs):
    """Simula una mezcla directa (balanced 2-way merge)."""
    
    # 1. Distribuir runs en 2 cintas (simuladas)
    tape1 = initial_runs[0::2] # Runs pares
    tape2 = initial_runs[1::2] # Runs impares

    print(f"  Distribuido: T1={tape1}, T2={tape2}")
    
    # 2. Mezclar hasta que solo quede un run
    while len(tape1) > 0 or len(tape2) > 0:
        
        new_tape1 = []
        new_tape2 = []
        
        # Toma runs de T1 y T2, los mezcla y los pone alternadamente en las nuevas cintas
        i = j = 0
        while i < len(tape1) or j < len(tape2):
            run1 = tape1[i] if i < len(tape1) else []
            run2 = tape2[j] if j < len(tape2) else []
            
            # heapq.merge mezcla dos listas ordenadas eficientemente
            merged_run = list(heapq.merge(run1, run2))
            
            # Distribuye el nuevo run (más largo)
            if (i + j) % 2 == 0:
                new_tape1.append(merged_run)
            else:
                new_tape2.append(merged_run)
            
            i += 1
            j += 1 # Avanzamos ambos, aunque uno esté vacío
            
            # Caso especial: T1 tiene más runs que T2
            if i < len(tape1) and j >= len(tape2):
                 if (i + j) % 2 == 0: new_tape1.append(tape1[i])
                 else: new_tape2.append(tape1[i])
                 i += 1
            # Caso especial: T2 tiene más runs que T1
            elif j < len(tape2) and i >= len(tape1):
                 if (i + j) % 2 == 0: new_tape1.append(tape2[j])
                 else: new_tape2.append(tape2[j])
                 j += 1


        # Las nuevas cintas se vuelven las cintas de entrada
        tape1 = new_tape1
        tape2 = new_tape2
        print(f"  Pasada: T1={tape1}, T2={tape2}")

        if len(tape1) == 1 and len(tape2) == 0:
            return tape1[0]
        if len(tape2) == 1 and len(tape1) == 0:
            return tape2[0]

# --- Demostración ---
print("\n--- Straight Merging ---")
# Usamos los runs de la demo anterior
runs = [[11, 12, 81, 94, 96], [17, 28, 35, 58, 99], [15, 41, 75]]
print(f"Straight Merging (Final): {straight_merging_2way(runs)}")